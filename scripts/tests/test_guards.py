"""Regression checks for copy, evidence, image and publication errors."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_publication import allowed, check_index
from validate_package import (is_active_png, validate_prompt_lock, validate_posting,
                              validate_required_files, validate_public_naming_and_evidence)


class GuardTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.pkg = self.root / "infographic-packages/2026-12-19-test-species"
        self.pkg.mkdir(parents=True)

    def test_empty_prompt(self):
        for name in ["image-prompt-ja.md", "infographic-copy-ja.md"]:
            (self.pkg / name).touch()
        errors = []
        validate_prompt_lock(self.pkg, errors)
        self.assertTrue(any("empty prompt" in e for e in errors))

    def test_empty_evidence_and_unresolved_records(self):
        path = self.pkg / "sources-qa.md"
        path.write_text("   \n", encoding="utf8")
        errors = []
        validate_required_files(self.pkg, errors, False)
        self.assertTrue(any("sources-qa.md: required file is empty" in e for e in errors))
        for record, ok in [("", False), ("Global LC published 2016", False),
                           ("Global LC assessed 1 March 2016, T10300A22190005", True),
                           ("No global IUCN assessment confirmed (checked 2027)", True)]:
            path.write_text("IUCN check: " + record, encoding="utf8")
            errors = []
            validate_public_naming_and_evidence(self.pkg, errors, [])
            self.assertEqual(not errors, ok, record)

    def test_wrong_language_and_broken_image(self):
        a, b = self.pkg / "source.png", self.pkg / "posting.png"
        Image.new("RGB", (20, 30), "red").save(a)
        for color in ("red", "blue"):
            Image.new("RGB", (1024, 1536), color).save(b)
            errors = []
            validate_posting(b, a, errors)
            self.assertEqual(bool(errors), color == "blue")
        b.write_bytes(b.read_bytes()[:24])
        errors = []
        validate_posting(b, a, errors)
        self.assertTrue(errors)

    def test_golden_is_not_old(self):
        self.assertTrue(is_active_png(Path("golden_rumped_sengi_english_posting.png")))
        self.assertFalse(is_active_png(Path("golden_english_posting_old.png")))
        self.assertFalse(is_active_png(Path("golden_english_posting_superseded_2025.png")))

    def test_publication_paths(self):
        base = self.pkg.relative_to(self.root).as_posix() + "/"
        for item in ("images/test_japanese_posting_2026-12-19.png", "x-post-ja.md",
                     "images/test_english_posting_2026-12-19.alt.txt"):
            self.assertTrue(allowed(base + item))
        for item in ("references/photo.jpg", "evidence/user.png", "images/screenshot.png",
                     "images/test_english_posting_2026-12-18.png", "unknown.md"):
            self.assertFalse(allowed(base + item))

    def test_staged_private_material_is_blocked(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        evidence = self.pkg / "evidence/record.pdf"
        evidence.parent.mkdir()
        evidence.write_bytes(b"fixture")
        (self.pkg / "README.md").touch()
        subprocess.run(["git", "add", "-f", "."], cwd=self.root, check=True)
        self.assertEqual(check_index(self.root), [evidence.relative_to(self.root).as_posix()])
