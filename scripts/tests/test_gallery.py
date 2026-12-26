from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_gallery as gallery


class GalleryTests(unittest.TestCase):
    def test_completion_refresh_and_recovery(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            archive, out = root / "infographic-packages", root / "gallery"
            out.mkdir()
            (out / "legacy.json").write_text("{}", encoding="utf8")
            (out / "template.html").write_text(
                '<script id="data" type="application/json">/*ARCHIVE*/</script>', encoding="utf8")
            ledger = archive / "INDEX.md"
            header = "## Completed / Avoid Repeating\n"
            rows = []
            for slug in ("2026-12-01-first", "2026-12-02-second"):
                pkg = archive / slug
                (pkg / "images").mkdir(parents=True)
                for word in ("japanese", "english"):
                    Image.new("RGB", (20, 30), "green").save(
                        pkg / "images" / f"test_{word}_posting_{slug[:10]}.png")
                rows.append(f"| {slug[:10]} | Test / テスト | *Testus specimen* | {slug} | completed, local-ready | Group: Birds. |\n")
            with patch.multiple(gallery, ARCHIVE=archive, OUT=out, ROOT=root):
                ledger.write_text(header + rows[0] + "## Incomplete\n" + rows[1], encoding="utf8")
                gallery.build(if_stale=True)
                old = (out / "index.html").read_bytes()
                with self.assertRaises(ValueError):
                    gallery.build(required=pkg)
                self.assertEqual((out / "index.html").read_bytes(), old)
                self.assertNotIn(pkg.name, (out / "CATALOG.md").read_text(encoding="utf8"))
                (out / "poster-only.json").write_text(
                    '{"2026-12-02-second":{"medium":"Gouache","enAlt":"Poster only"}}', encoding="utf8")
                ledger.write_text(header + "".join(rows), encoding="utf8")
                gallery.build(required=pkg)
                self.assertIn(pkg.name, (out / "index.html").read_text(encoding="utf8"))
                self.assertIn("Poster only", (out / "index.html").read_text(encoding="utf8"))
                catalog = (out / "CATALOG.md").read_text(encoding="utf8")
                for lang in ("japanese", "english"):
                    self.assertIn(f"{pkg.name}/images/test_{lang}_posting_2026-12-02.png", catalog)
                self.assertEqual(len(list((out / "thumbs").glob("*.webp"))), 4)
                with patch.object(gallery, "collect", side_effect=AssertionError):
                    gallery.build(if_stale=True)

    def test_archived_status(self):
        self.assertEqual(gallery.status("IUCN Red List 2017: Critically Endangered (CR)"), "CR")
        self.assertEqual(gallery.status("IUCN Red List 2021 LC"), "LC")
        self.assertEqual(gallery.status("No global IUCN assessment confirmed (checked 2026)"), "")

    def test_only_completed_and_selected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            archive = root / "infographic-packages"
            slug = "2026-12-01-golden-test"
            pkg = archive / slug
            (pkg / "images").mkdir(parents=True)
            (root / "legacy.json").write_text("{}", encoding="utf8")
            row = f"| 2026-12-01 | Test / テスト | *Testus specimen* | {slug} | completed | Region: Asia. Group: Birds. |\n"
            (archive / "INDEX.md").write_text(
                "## Completed / Avoid Repeating\n" + row + "## Incomplete\n" + row,
                encoding="utf8")
            for word in ["japanese", "english"]:
                for prefix in ["golden", "rejected"]:
                    (pkg / "images" / f"{prefix}_{word}_posting_2026-12-01.png").touch()
            with patch.multiple(gallery, ARCHIVE=archive, OUT=root, ROOT=root):
                items = gallery.collect()
                self.assertEqual(len(items), 1)
                self.assertEqual(items[0]["ja"], "テスト")
                self.assertIn("golden_english_posting", items[0]["enImg"])
                self.assertEqual(items[0]["areas"], ["Asia"])
                (pkg / "images/extra_japanese_posting_2026-12-01.png").touch()
                with self.assertRaises(ValueError):
                    gallery.collect()
