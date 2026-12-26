"""Read-only publication plan and Git index guard. No staging or network access."""
import argparse
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import shlex

ROOT = Path(__file__).resolve().parents[1]
APPROVED_EXTRAS: set[str] = set()  # Reviewed archive-relative paths only, no wildcards.
ARCHIVE = "infographic-packages"
DOCS = {"README.md", "sources-qa.md", "thread-drafts.md", "image-prompt-base.md"}
DOCS.update(f"{kind}-{lang}.md" for kind in ("image-prompt", "infographic-copy", "x-post")
            for lang in ("ja", "en"))
PACKAGE = re.compile(r"(\d{4}-\d{2}-\d{2})-[a-z0-9-]+")
ASSET = re.compile(r"[a-z0-9_]+_(?:japanese|english)_(?:imagegen|posting)_(\d{4}-\d{2}-\d{2})"
                   r"(?:\.png|\.(?:caption|story-reply|alt|source-note)\.txt)")


def allowed(name: str) -> bool:
    parts = PurePosixPath(name).parts
    if not parts or parts[0].lower() != ARCHIVE:
        return True  # Ordinary project maintenance outside the package archive.
    if name == ARCHIVE + "/INDEX.md" or name in APPROVED_EXTRAS:
        return True
    if len(parts) < 3 or not (pkg := PACKAGE.fullmatch(parts[1])):
        return False
    if len(parts) == 3:
        return parts[-1] in DOCS
    if len(parts) != 4 or parts[2] != "images":
        return False
    asset = ASSET.fullmatch(parts[-1])
    return bool(asset and asset[1] == pkg[1] and
                not re.search(r"(?:^|_)(?:old|draft|candidate|rejected|superseded|screenshot|evidence|reference)_", parts[-1]))


def check_index(root: Path, package: str | None = None) -> list[str]:
    # Check staged names and file modes, even if ignored/force-added. Disable rename detection
    # so moving a file into a private directory is checked as an addition.
    output = subprocess.check_output(
        ["git", "diff", "--cached", "--raw", "--no-renames", "--diff-filter=ACMT", "-z"],
        cwd=root,
    ).split(b"\0")
    denied = []
    for meta, raw in zip(output[::2], output[1::2]):
        name = raw.decode("utf-8", "replace")
        scoped = not package or name == ARCHIVE + "/INDEX.md" or name.startswith(f"{ARCHIVE}/{package}/")
        regular = meta.split()[1] in (b"100644", b"100755")
        if not scoped or not allowed(name) or (name.lower().startswith(ARCHIVE + "/") and not regular):
            denied.append(name)
    return denied


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", nargs="?", type=Path, help="package to preview or limit staged scope")
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--install-hook", action="store_true", help="install only if no pre-commit hook exists")
    args = parser.parse_args()
    if args.install_hook:
        hooks = subprocess.check_output(["git", "rev-parse", "--git-path", "hooks"], cwd=ROOT, text=True).strip()
        hook = (ROOT / hooks / "pre-commit").resolve()
        if hook.parent != ROOT / ".git" / "hooks":
            parser.error(f"non-default hook path, install manually: {hook}")
        exe = shlex.quote(Path(sys.executable).as_posix())
        command = f'#!/bin/sh\nexec {exe} -B scripts/check_publication.py --staged\n'
        if hook.exists() and hook.read_text(encoding="utf-8") == command:
            return 0
        with hook.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(command)
        hook.chmod(0o755)
        print(f"Installed {hook}")
        return 0
    pkg = args.package.resolve() if args.package else None
    if pkg and (not pkg.is_dir() or pkg.parent != ROOT / ARCHIVE or not PACKAGE.fullmatch(pkg.name)):
        parser.error("expected a dated package directory")
    if args.staged:
        denied = check_index(ROOT, pkg.name if pkg else None)
        for name in denied:
            print(f"BLOCKED: {name}", file=sys.stderr)
        return int(bool(denied))
    if not pkg:
        parser.error("provide a package or --staged")
    for path in sorted(pkg.rglob("*")):
        if path.is_file() or path.is_symlink():
            name = path.relative_to(ROOT).as_posix()
            ok = allowed(name) and not path.is_symlink() and path.resolve() == path
            print("INCLUDE" if ok else "LOCAL  ", name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
