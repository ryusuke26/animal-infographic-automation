"""Build the offline field guide from completed ledger entries only."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
import json
from pathlib import Path
import re
from urllib.parse import quote, unquote

from PIL import Image, ImageOps

from validate_package import EDITORIAL_CLASSIFICATION_GROUPS, TEXT_BLOCK_RE, is_active_png

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "infographic-packages"
OUT = ROOT / "gallery"
PURPLE = "../infographic_package_purple_frog_2026-04-28.md"
REGIONS = {
    "Asia": r"asia|japan|india\b|china|indonesia|himalaya|philippines|taiwan|türki|nepal",
    "Africa": r"africa|madagascar|seychelles|mauritius|congo|cameroon|tanzania|sahara",
    "Europe": r"europ|eurasia|mediterranean|romania|madeira",
    "North America": r"north america|united states|canada|mexico|carolina|alaska",
    "Central America": r"central (and south )?america|caribbean|honduras|cuba|trinidad",
    "South America": r"south america|brazil|chile|ecuador|argentina|colombia",
    "Oceania": r"oceania|australia|new zealand|guinea|hawai|new caledonia",
    "Ocean": r"ocean\b|atlantic|pacific(?! northwest)|sea of japan|antarctic|arctic",
}
MEDIA = {
    "Print": r"woodblock|woodcut|linocut|lithograph|engraving|etching|shin-hanga|copperplate",
    "Collage": r"collage|cut.paper",
    "Gouache": r"gouache",
    "Watercolor": r"watercolou?r|ink.wash",
    "Drawing": r"charcoal|chalk|graphite|pencil",
    "Pastel": r"crayon|pastel|クレヨン|パステル",
}
CATEGORIES = {"CR": "Critically Endangered", "EN": "Endangered", "VU": "Vulnerable",
              "NT": "Near Threatened", "LC": "Least Concern", "DD": "Data Deficient",
              "EW": "Extinct in the Wild", "EX": "Extinct"}


def first_file(pkg, names):
    for name in names:
        path = pkg / name
        if path.is_file():
            return path.read_text(encoding="utf-8-sig")
    return ""


def status(copy):
    for m in re.finditer("IUCN", copy, re.I):
        excerpt = copy[m.end():m.end()+100].split("\n\n")[0]
        if re.search(r"not evaluated|assessment confirmed|not assessed", excerpt, re.I):
            return ""
        for code, category in CATEGORIES.items():
            if re.search(r"\b" + code + r"\b", excerpt) or re.search(r"\b" + category + r"\b", excerpt, re.I):
                return code
    return ""


def medium(pkg):
    key = pkg.name[11:].replace("-", "_")
    text = first_file(pkg, ("image-prompt-ja.md", "prompt-japanese.md", "image-prompts-ja.md",
                            "prompt-ja.txt", "image-prompt-base.md", "olm_japanese_prompt.txt",
                            "image-prompt-japanese.md", "japanese-image-prompt.md",
                            f"{key}_image_prompt_ja.txt", f"{key}_image_prompt_ja.md",
                            f"{key}_japanese_image_prompt_{pkg.name[:10]}.md", "image-prompt-en.md"))
    style = re.search(r"(?im)^.{0,4}style(?:/medium| and medium)?\b.{0,380}", text)
    snippet = style[0] if style else text[:1800]
    hits = [(m.start(), label) for label, regex in MEDIA.items()
            if (m := re.search(regex, snippet, re.I))]
    return min(hits)[1] if hits else ""


def select_png(pkg, day, lang):
    word = {"ja": "japanese", "en": "english"}[lang]
    if pkg.name == Path(PURPLE).name:
        return ROOT / "generated_infographics" / f"purple_frog_{lang}_{day}.png"
    if day < "2026-05-02":
        matches = [p for p in pkg.glob("*.png") if re.fullmatch(
            rf"[\w-]+(?:-{lang}(?:-generated)?|_{word}_generated)\.png", p.name)]
    else:
        kind = "posting" if day >= "2026-06-13" else "imagegen"
        matches = list((pkg / "images").glob(f"*_{word}_{kind}_{day}.png"))
    matches = [p for p in matches if is_active_png(p)]
    if len(matches) != 1 or matches[0].resolve() != matches[0]:
        raise ValueError(f"{pkg.name} {lang}: expected one canonical PNG, found {len(matches)}")
    return matches[0]


def collect():
    legacy = json.loads((OUT / "legacy.json").read_text(encoding="utf8"))
    # These entries have public artwork but their production documents stay local.
    public = json.loads(first_file(OUT, ["poster-only.json"]) or "{}")
    ledger = (ARCHIVE / "INDEX.md").read_text(encoding="utf8")
    section = ledger.split("## Completed / Avoid Repeating", 1)[1].split("\n## ", 1)[0]
    entries = []
    seen = set()
    for line in section.splitlines():
        if not re.match(r"^\|\s*20\d\d-", line):
            continue
        day, title, latin, slug, state, notes = [x.strip() for x in line.split("|", 7)[1:7]]
        slug = slug.strip(chr(96))
        if not state.startswith("completed"):
            continue
        if slug in seen or (slug != PURPLE and not re.fullmatch(day + r"-[a-z0-9-]+", slug)):
            raise ValueError(f"Unexpected or duplicate ledger path: {slug}")
        seen.add(slug)
        pkg = ARCHIVE / slug
        if slug != PURPLE and pkg.resolve() != pkg:
            raise ValueError(f"Unexpected package link: {slug}")
        aliases = title.split(" / ")
        ja = next((s for s in aliases if re.search(r"[ぁ-ヿ一-鿿]", s)), aliases[-1])
        group, region = legacy.get(slug, ["", ""])
        if m := re.search(r"Group:\s*(" + "|".join(EDITORIAL_CLASSIFICATION_GROUPS) + ")", notes):
            group = m[1]
        if m := re.search(r"Region:\s*(.+?)(?:\.\s|Group:|$)", notes):
            region = m[1]
        areas = [label for label, pattern in REGIONS.items() if re.search(pattern, region, re.I)]
        key = pkg.name[11:].replace("-", "_")
        copy = first_file(pkg, ("infographic-copy-en.md", "copy-english.md", "copy-en.txt", "caption-en.txt",
                                "english-infographic-copy.md", f"{key}_infographic_copy_en.md",
                                f"{key}_english_x_post_{day}.md"))
        item = dict(id="purple-frog" if slug == PURPLE else slug, day=day, en=aliases[0],
                    ja=ja, aliases=title, latin=latin.strip("* "), group=group, areas=areas,
                    status=status(copy), medium=medium(pkg))
        for lang in ("ja", "en"):
            path = select_png(pkg, day, lang)
            blocks = TEXT_BLOCK_RE.findall(first_file(pkg, [f"x-post-{lang}.md"]))
            item[lang+"Img"] = "../" + quote(path.relative_to(ROOT).as_posix())
            item[lang+"Thumb"] = "thumbs/" + item["id"] + "-" + lang + ".webp"
            if len(blocks) in (3, 4):
                item[lang+"Alt"] = blocks[-2].strip()
                if len(blocks) == 4:
                    item[lang+"Hook"] = blocks[0].strip().splitlines()[0]
        for field in ("medium", "status", "jaHook", "enHook", "jaAlt", "enAlt"):
            if not item.get(field) and field in public.get(slug, {}):
                item[field] = public[slug][field]
        entries.append(item)
    if not entries:
        raise ValueError("No completed entries")
    return entries[::-1]


def thumbnail(pair):
    item, lang = pair
    path = OUT / unquote(item[lang+"Img"])
    dest = OUT / item[lang+"Thumb"]
    if dest.is_file() and dest.stat().st_mtime_ns >= path.stat().st_mtime_ns:
        return
    with Image.open(path, formats=["PNG"]) as im:
        image = ImageOps.exif_transpose(im).convert("RGB")
        image.thumbnail((480, 720), Image.Resampling.LANCZOS)
        tmp = dest.with_suffix(".tmp")
        image.save(tmp, "WEBP", quality=85)
        tmp.replace(dest)


def catalog(items):
    """Render a script-free, browsable GitHub preview from the same entries."""
    lines = ["# 世界の生きもの図鑑", "",
             f"全{len(items)}作品。画像で日本語版、英名で英語版を開けるよ。[検索できる図鑑の使い方](README.md)",
             "", "Select a poster for Japanese or its English name for the English edition.", ""]
    months = list(dict.fromkeys(i["day"][:7] for i in items))
    lines.extend([" · ".join(f"[{m}](#{m})" for m in months), ""])
    for month, batch in groupby(items, key=lambda i: i["day"][:7]):
        lines.extend([f"## {month}", "", "| | | | |", "|:---:|:---:|:---:|:---:|"])
        cells = []
        for i in batch:
            cells.append(f"[![{i['ja']}]({i['jaThumb']})]({i['jaImg']})<br>"
                         f"{i['ja']}<br>[{i['en']}]({i['enImg']})")
        cells.extend([""] * (-len(cells) % 4))
        for offset in range(0, len(cells), 4):
            lines.append("| " + " | ".join(cells[offset:offset+4]) + " |")
        lines.append("")
    return "\n".join(lines)


def build(required=None, if_stale=False):
    output = OUT / "index.html"
    template = OUT / "template.html"
    inputs = (ARCHIVE / "INDEX.md", template, OUT / "legacy.json", Path(__file__))
    markdown = OUT / "CATALOG.md"
    if (OUT / "poster-only.json").exists():
        inputs += (OUT / "poster-only.json",)
    if if_stale and output.is_file() and output.stat().st_size and markdown.is_file() and (OUT / "thumbs").is_dir():
        if min(output.stat().st_mtime_ns, markdown.stat().st_mtime_ns) >= max(path.stat().st_mtime_ns for path in inputs):
            print("Gallery already current with the ledger.")
            return
    items = collect()
    selected = None
    if required is not None:
        pkg = required.resolve()
        selected = next((item for item in items if item["id"] == pkg.name), None)
        if pkg.parent != ARCHIVE or not selected:
            raise ValueError(f"Package not in the completed ledger: {pkg}")
    (OUT / "thumbs").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(thumbnail, [(i, lang) for i in items for lang in ("ja", "en")]))
    data = json.dumps(items, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    layout = template.read_text(encoding="utf8")
    if layout.count("/*ARCHIVE*/") != 1:
        raise ValueError("Expected one gallery data placeholder")
    page = layout.replace("/*ARCHIVE*/", data)
    tmp = OUT / "index.html.tmp"
    tmp.write_text(page, encoding="utf8")
    if selected:
        content = tmp.read_text(encoding="utf8")
        embedded = json.loads(content.split('<script id="data" type="application/json">', 1)[1].split("</script>", 1)[0])
        if selected not in embedded:
            raise ValueError(f"Missing gallery record: {selected['id']}")
        for lang in ("ja", "en"):
            with Image.open(OUT / selected[lang+"Thumb"], formats=["WEBP"]) as preview:
                preview.load()
    md_tmp = OUT / "CATALOG.md.tmp"
    md_tmp.write_text(catalog(items), encoding="utf8", newline="\n")
    md_tmp.replace(markdown)
    tmp.replace(output)
    print(f"{len(items)} bilingual entries, {len(items)*2} posters: {output}")
    if selected:
        print(f"Verified gallery entry and both thumbnails: {selected['id']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--require-package", type=Path, help="verify this completed package before replacing the gallery")
    mode.add_argument("--if-stale", action="store_true", help="catch up after an interrupted ledger update")
    args = parser.parse_args()
    build(args.require_package, args.if_stale)


if __name__ == "__main__":
    main()
