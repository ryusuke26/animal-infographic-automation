#!/usr/bin/env python3
"""Validate a daily infographic package with cheap mechanical checks."""

from __future__ import annotations

import argparse
from datetime import date
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageOps
from normalize_poster import DEFAULT_SIZE
from validate_direct_poster import validate_direct_poster


COMMON_REQUIRED_FILES = (
    "README.md",
    "sources-qa.md",
    "infographic-copy-ja.md",
    "infographic-copy-en.md",
    "x-post-ja.md",
    "x-post-en.md",
)
FAST_RUN_REQUIRED_FILES = ("image-prompt-base.md",)
LEGACY_REQUIRED_FILES = ("image-prompt-ja.md", "image-prompt-en.md")
LANGUAGES = {
    "ja": "japanese",
    "en": "english",
}
ACTIVE_EXCLUDE_WORDS = (
    "superseded",
    "rejected",
    "draft",
    "candidate",
    "old",
    "textsafe",
)
TEXT_SUFFIXES = (".css", ".html", ".js", ".json", ".md", ".svg", ".txt")
TEXT_BLOCK_RE = re.compile(r"```text\r?\n(.*?)\r?\n```", re.DOTALL)
LEGACY_SIDECAR_KINDS = ("caption", "alt", "source-note")
STORY_SIDECAR_KINDS = ("caption", "story-reply", "alt", "source-note")
STORY_REPLY_START = date(2026, 7, 28)
DIRECT_SOURCE_GATE_START = date(2026, 7, 26)
EDITORIAL_CLASSIFICATION_START = date(2026, 8, 7)
EDITORIAL_CLASSIFICATION_GROUPS = (
    "Mammals",
    "Birds",
    "Reptiles",
    "Amphibians",
    "Fishes",
    "Insects",
    "Other invertebrates",
    "Plants",
    "Fungi and lichens",
)
DATE_RE = re.compile(r"(?<!\d)(20\d{2})-(\d{2})-(\d{2})(?!\d)")
PUBLIC_NAMING_LABELS = (
    "英名の音写",
    "仮称",
    "暫定和名",
    "unofficial translation",
)


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def package_date_for(path: Path) -> date | None:
    dated_matches = DATE_RE.findall(str(path))
    return date(*map(int, dated_matches[-1])) if dated_matches else None


def sidecar_kinds_for(package: Path) -> tuple[str, ...]:
    package_date = package_date_for(package)
    if package_date is None or package_date >= STORY_REPLY_START:
        return STORY_SIDECAR_KINDS
    return LEGACY_SIDECAR_KINDS


def read_utf8(path: Path, errors: list[str]) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read as UTF-8: {exc}")
        return ""


def clean_scientific_name(value: str) -> str:
    return value.strip().strip("*_`").strip()


def find_field(text: str, label: str) -> str | None:
    match = re.search(rf"^{re.escape(label)}:\s*(.+?)\s*$", text, re.MULTILINE)
    if not match:
        return None
    return match.group(1).strip()


def parse_locked_copy(path: Path, errors: list[str]) -> list[str]:
    text = read_utf8(path, errors)
    if not text.strip():
        errors.append(f"{path}: empty copy")
        return []

    title = find_field(text, "Title")
    scientific = find_field(text, "Scientific name")
    if not title:
        errors.append(f"{path}: missing 'Title:' field")
    if not scientific:
        errors.append(f"{path}: missing 'Scientific name:' field")

    labels: list[str] = []
    copy_format = find_field(text, "Copy format")
    if copy_format not in (None, "cards-v2"):
        errors.append(f"{path}: unsupported Copy format: {copy_format}")
        return []
    cards_v2 = copy_format == "cards-v2"
    labels_match = re.search(
        r"Observation (?:labels|cards):\s*(.*?)\n\s*Footer/status:",
        text,
        re.DOTALL | re.IGNORECASE,
    )
    if not labels_match:
        errors.append(f"{path}: missing Observation labels/cards or Footer/status section")
    elif cards_v2:
        lines = [line.strip() for line in labels_match.group(1).splitlines() if line.strip()]
        if len(lines) != 6:
            errors.append(f"{path}: cards-v2 needs exactly 3 heading/explanation pairs")
            return []
        for number in range(1, 4):
            heading = re.fullmatch(rf"{number}\. Heading: (.+)", lines[(number - 1) * 2])
            explanation = re.fullmatch(r"Explanation: (.+)", lines[(number - 1) * 2 + 1])
            if not heading or not explanation:
                errors.append(f"{path}: card {number} needs a heading and explanation in order")
                return []
            if not heading.group(1).strip() or not explanation.group(1).strip():
                errors.append(f"{path}: card {number} heading/explanation must not be blank")
                return []
            labels.extend([heading.group(1).strip(), explanation.group(1).strip()])
    else:
        for line in labels_match.group(1).splitlines():
            match = re.match(r"\s*\d+\.\s*(.+?)\s*$", line)
            if match:
                labels.append(match.group(1).strip())
        if len(labels) != 3:
            errors.append(f"{path}: expected exactly 3 observation labels, found {len(labels)}")

    footer = None
    footer_match = re.search(r"Footer/status:\s*(.*)\Z", text, re.DOTALL | re.IGNORECASE)
    if not footer_match:
        errors.append(f"{path}: missing 'Footer/status:' section")
    else:
        footer_lines = [line.strip() for line in footer_match.group(1).splitlines() if line.strip()]
        if footer_lines:
            footer = footer_lines[0]
        else:
            errors.append(f"{path}: footer/status is empty")

    if not (title and scientific and footer and len(labels) == (6 if cards_v2 else 3)):
        return []
    return [title, clean_scientific_name(scientific), *labels, footer]


def parse_prompt_text(path: Path, errors: list[str]) -> list[str]:
    text = read_utf8(path, errors)
    if not text.strip():
        errors.append(f"{path}: empty prompt")
        return []

    lines = text.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip().lower() == "text, verbatim:")
    except StopIteration:
        errors.append(f"{path}: missing 'Text, verbatim:' block")
        return []

    quoted: list[str] = []
    for line in lines[start + 1 :]:
        stripped = line.strip()
        if not stripped and not quoted:
            continue
        if stripped.startswith('"') and stripped.endswith('"') and len(stripped) >= 2:
            quoted.append(stripped[1:-1])
            continue
        if quoted:
            break
    if not quoted:
        errors.append(f"{path}: no quoted text found after 'Text, verbatim:'")
    return quoted


def validate_prompt_lock(package: Path, errors: list[str]) -> None:
    for lang in ("ja", "en"):
        copy_path = package / f"infographic-copy-{lang}.md"
        prompt_path = package / f"image-prompt-{lang}.md"
        if not copy_path.is_file() or not prompt_path.is_file():
            continue
        expected = parse_locked_copy(copy_path, errors)
        actual = parse_prompt_text(prompt_path, errors)
        if expected and actual and expected != actual:
            errors.append(
                f"{prompt_path}: Text, verbatim does not exactly match {copy_path.name}\n"
                f"  expected: {expected}\n"
                f"  actual:   {actual}"
            )


def png_dimensions(path: Path) -> tuple[int, int]:
    with Image.open(path, formats=["PNG"]) as image:
        image.verify()
    with Image.open(path, formats=["PNG"]) as image:
        image.load()
        return image.size


def validate_posting(path: Path, source: Path | None, errors: list[str]) -> None:
    try:
        size = png_dimensions(path)
        if size != DEFAULT_SIZE:
            errors.append(f"{path}: expected posting PNG 1024x1536, got {size}")
            return
        if source:
            with Image.open(source) as original, Image.open(path) as posting:
                expected = ImageOps.exif_transpose(original).convert("RGB").resize(
                    DEFAULT_SIZE, Image.Resampling.LANCZOS
                )
                if (posting.convert("RGBA").getchannel("A").getextrema() != (255, 255)
                        or ImageChops.difference(expected, posting.convert("RGB")).getbbox()):
                    errors.append(f"{path}: pixels differ from normalized {source.name}")
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        errors.append(f"{path}: cannot decode or compare PNG: {exc}")


def is_active_png(path: Path) -> bool:
    tokens = re.split(r"[^a-z0-9]+", path.stem.lower())
    return not any(word in tokens for word in ACTIVE_EXCLUDE_WORDS)


def is_vertical_two_to_three(width: int, height: int) -> bool:
    tolerance = max(3, int(max(width, height) * 0.005))
    return abs(width * 3 - height * 2) <= tolerance


def is_fast_run(package: Path, errors: list[str]) -> bool:
    readme = package / "README.md"
    if not readme.is_file():
        return False
    text = read_utf8(readme, errors)
    return bool(re.search(r"Workflow mode:\s*`?Fast Run`?", text, re.IGNORECASE))


def validate_editorial_classification(package: Path, errors: list[str]) -> None:
    package_date = package_date_for(package)
    if package_date is not None and package_date < EDITORIAL_CLASSIFICATION_START:
        return

    readme = package / "README.md"
    if not readme.is_file():
        return
    text = read_utf8(readme, errors)
    value = find_field(text, "Editorial classification group")
    if not value:
        errors.append(
            f"{readme}: missing 'Editorial classification group:' field"
        )
        return
    value = value.strip().strip("`")
    if value not in EDITORIAL_CLASSIFICATION_GROUPS:
        allowed = ", ".join(EDITORIAL_CLASSIFICATION_GROUPS)
        errors.append(
            f"{readme}: unsupported editorial classification group {value!r}; "
            f"expected one of: {allowed}"
        )


def validate_fast_prompt(package: Path, errors: list[str]) -> None:
    prompt = package / "image-prompt-base.md"
    if not prompt.is_file():
        return
    text = read_utf8(prompt, errors)
    if "Text policy: no text" not in text:
        errors.append(
            f"{prompt}: Fast Run base prompt must contain "
            "'Text policy: no text'"
        )
    if "Text, verbatim:" in text:
        errors.append(
            f"{prompt}: Fast Run base prompt must not contain a "
            "'Text, verbatim:' block"
        )


def validate_pngs(
    package: Path,
    errors: list[str],
    warnings: list[str],
    fast_run: bool,
) -> None:
    images = package / "images"
    if not images.is_dir():
        errors.append(f"{images}: missing images directory")
        return

    if fast_run:
        bases = sorted(
            path
            for path in images.glob("*_base_imagegen*.png")
            if is_active_png(path)
        )
        if not bases:
            errors.append(f"{images}: no active text-free base Image Gen PNG found")
        if len(bases) > 1:
            warnings.append(
                f"{images}: multiple active base Image Gen PNGs found: "
                f"{[path.name for path in bases]}"
            )
        for path in bases:
            try:
                width, height = png_dimensions(path)
            except (OSError, ValueError) as exc:
                errors.append(f"{path}: cannot read PNG dimensions: {exc}")
                continue
            if not is_vertical_two_to_three(width, height):
                errors.append(
                    f"{path}: expected vertical 2:3 text-free base, "
                    f"got {width}x{height}"
                )

    package_date = package_date_for(package)
    strict_direct_gate = (
        package_date is None or package_date >= DIRECT_SOURCE_GATE_START
    )

    for lang, word in LANGUAGES.items():
        direct: list[Path] = []
        if not fast_run:
            direct = sorted(
                p
                for p in images.glob(f"*_{word}_imagegen*.png")
                if is_active_png(p)
            )
        posting = sorted(
            p
            for p in images.glob(f"*_{word}_posting*.png")
            if is_active_png(p)
        )

        if not fast_run and not direct:
            errors.append(f"{images}: no active {word} direct Image Gen PNG found")
        if not posting:
            errors.append(f"{images}: no active {word} posting PNG found")
        if len(direct) > 1:
            errors.append(f"{images}: multiple active {word} direct PNGs found: {[p.name for p in direct]}")
        if len(posting) > 1:
            errors.append(f"{images}: multiple active {word} posting PNGs found: {[p.name for p in posting]}")

        for path in direct:
            if strict_direct_gate:
                errors.extend(validate_direct_poster(path))
            else:
                try:
                    width, height = png_dimensions(path)
                except (OSError, ValueError) as exc:
                    errors.append(f"{path}: cannot read PNG dimensions: {exc}")
                    continue
                if not is_vertical_two_to_three(width, height):
                    errors.append(
                        f"{path}: expected vertical 2:3 source, got {width}x{height}"
                    )

        for path in posting:
            source = direct[0] if strict_direct_gate and len(direct) == 1 else None
            validate_posting(path, source, errors)


def validate_required_files(
    package: Path,
    errors: list[str],
    fast_run: bool,
) -> None:
    required = COMMON_REQUIRED_FILES + (
        FAST_RUN_REQUIRED_FILES if fast_run else LEGACY_REQUIRED_FILES
    )
    for name in required:
        path = package / name
        if not path.is_file():
            errors.append(f"{path}: required file is missing")
        elif not read_utf8(path, errors).strip():
            errors.append(f"{path}: required file is empty")


def validate_text_whitespace(package: Path, errors: list[str]) -> None:
    for path in sorted(package.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        except (OSError, UnicodeError) as exc:
            errors.append(f"{path}: cannot read text for whitespace check: {exc}")
            continue
        for index, line in enumerate(lines, start=1):
            body = line.rstrip("\r\n")
            if body.rstrip(" \t") != body:
                errors.append(f"{path}:{index}: trailing whitespace")


def run_command(args: list[str], cwd: Path) -> tuple[int, str]:
    completed = subprocess.run(
        args,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    return completed.returncode, completed.stdout.strip()


def validate_x_posts(package: Path, repo_root: Path, errors: list[str]) -> None:
    script = repo_root / "scripts" / "validate_x_post_format.py"
    if not script.is_file():
        errors.append(f"{script}: X-post validator is missing")
        return
    ja_path = package / "x-post-ja.md"
    en_path = package / "x-post-en.md"
    if not ja_path.is_file() or not en_path.is_file():
        return
    code, output = run_command(
        [
            sys.executable,
            str(script),
            "--ja",
            str(ja_path),
            "--en",
            str(en_path),
        ],
        repo_root,
    )
    if code != 0:
        errors.append(f"validate_x_post_format.py failed:\n{output}")


def validate_copy_ready_sidecars(package: Path, errors: list[str]) -> None:
    images = package / "images"
    readme_path = package / "README.md"
    readme = read_utf8(readme_path, errors) if readme_path.is_file() else ""

    for lang in LANGUAGES:
        x_name = f"x-post-{lang}.md"
        if not re.search(rf"\[[^\]]+\]\({re.escape(x_name)}\)", readme):
            errors.append(
                f"{readme_path}: missing prominent combined posting-set link to {x_name}"
            )

    for lang, word in LANGUAGES.items():
        x_path = package / f"x-post-{lang}.md"
        if not x_path.is_file():
            continue
        blocks = TEXT_BLOCK_RE.findall(read_utf8(x_path, errors))
        sidecar_kinds = sidecar_kinds_for(package)
        if len(blocks) != len(sidecar_kinds):
            continue

        posting_pngs = sorted(
            path
            for path in images.glob(f"*_{word}_posting*.png")
            if is_active_png(path)
        )
        for posting in posting_pngs:
            for kind, expected in zip(sidecar_kinds, blocks):
                sidecar = posting.with_suffix(f".{kind}.txt")
                if not sidecar.is_file():
                    errors.append(f"{sidecar}: required copy-ready sidecar is missing")
                    continue
                actual = read_utf8(sidecar, errors)
                if actual.strip() != expected.strip():
                    errors.append(
                        f"{sidecar}: content does not match the corresponding "
                        f"fenced text block in {x_path.name}"
                    )
                if sidecar.name not in readme:
                    errors.append(f"{readme_path}: missing link to {sidecar.name}")


def validate_public_naming_and_evidence(
    package: Path, errors: list[str], warnings: list[str]
) -> None:
    public_files = (
        package / "infographic-copy-ja.md",
        package / "image-prompt-ja.md",
        package / "x-post-ja.md",
    )
    for path in public_files:
        if not path.is_file():
            continue
        text = read_utf8(path, errors)
        for label in PUBLIC_NAMING_LABELS:
            if label.casefold() in text.casefold():
                errors.append(
                    f"{path}: editorial naming label {label!r} must stay in "
                    "sources-qa.md, not public copy"
                )

    sources_path = package / "sources-qa.md"
    if sources_path.is_file():
        sources = read_utf8(sources_path, errors)
        records = re.findall(r"(?im)^[ \t*-]*IUCN check:[ \t]*(.*)$", sources)
        record = records[-1].strip() if records else ""
        current = (package_date_for(package) or date.max) >= date(2026, 11, 1)
        if not record:
            (errors if current else warnings).append(f"{sources_path}: missing 'IUCN check:' evidence record")
        elif current:
            no_record = re.search(r"No global IUCN assessment confirmed \(checked 20\d\d\)", record, re.I)
            if not no_record:
                for field, pattern in (
                    ("scope", r"\bGlobal\b"),
                    ("category", r"\b(?:(?-i:LC|NT|VU|EN|CR|EW|EX|DD)|Least Concern|Near Threatened|Vulnerable|Endangered|Extinct|Data Deficient)\b"),
                    ("assessment date", r"assessed[ :]*\d{1,2} *[a-z]+ *(?:19|20)\d\d|assessed[ :]*(?:19|20)\d\d-\d\d-\d\d"),
                    ("record ID or URL", r"T\d+A\d+|iucnredlist\.org/(?:species|en)/\d+/\d+"),
                ):
                    if not re.search(pattern, record, re.I):
                        errors.append(f"{sources_path}: IUCN check missing {field}")
        if (
            "IUCN check: confirmed via official partner/fallback route" in sources
            and "Public source-note caveat:" not in sources
        ):
            errors.append(
                f"{sources_path}: partner/fallback IUCN route needs a "
                "documented public source-note caveat"
            )
        if "IUCN check: confirmed via official partner/fallback route" in sources:
            caveat_markers = {
                "ja": ("確認できず", "表示でき", "ブロック", "利用でき"),
                "en": ("blocked", "could not", "did not render", "unavailable"),
            }
            for lang, markers in caveat_markers.items():
                x_path = package / f"x-post-{lang}.md"
                if not x_path.is_file():
                    continue
                blocks = TEXT_BLOCK_RE.findall(read_utf8(x_path, errors))
                if len(blocks) != len(sidecar_kinds_for(package)):
                    continue
                source_note = blocks[-1].casefold()
                if not any(marker.casefold() in source_note for marker in markers):
                    errors.append(
                        f"{x_path}: partner/fallback IUCN route requires the "
                        "source/context reply to disclose the direct-record access caveat"
                    )


def validate_git_diff(package: Path, repo_root: Path, errors: list[str], warnings: list[str]) -> None:
    try:
        package_arg = rel(package, repo_root)
    except OSError as exc:
        warnings.append(f"cannot prepare git diff --check path: {exc}")
        return
    code, output = run_command(["git", "diff", "--check", "--", package_arg], repo_root)
    if code != 0:
        errors.append(f"git diff --check failed for {package_arg}:\n{output}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path, help="infographic package directory")
    parser.add_argument(
        "--pre-image",
        action="store_true",
        help=(
            "validate Evidence/Copy Lock inputs before visual production; "
            "skip poster PNG and posting-sidecar requirements"
        ),
    )
    parser.add_argument("--skip-git", action="store_true", help="skip git diff --check")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    package = args.package.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not package.is_dir():
        print(f"ERROR: {package}: package directory does not exist", file=sys.stderr)
        return 1

    fast_run = is_fast_run(package, errors)
    validate_required_files(package, errors, fast_run)
    validate_editorial_classification(package, errors)
    if fast_run:
        validate_fast_prompt(package, errors)
    else:
        validate_prompt_lock(package, errors)
    validate_x_posts(package, repo_root, errors)
    validate_public_naming_and_evidence(package, errors, warnings)
    validate_text_whitespace(package, errors)
    if not args.pre_image:
        validate_pngs(package, errors, warnings, fast_run)
        validate_copy_ready_sidecars(package, errors)
    if not args.skip_git:
        validate_git_diff(package, repo_root, errors, warnings)

    for warning in warnings:
        print(f"WARNING: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    if args.pre_image:
        print(f"OK: {rel(package, repo_root)} passed pre-visual Copy Lock QA")
    else:
        print(f"OK: {rel(package, repo_root)} passed package QA")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
