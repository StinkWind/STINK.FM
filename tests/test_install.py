import sys
import re
import shutil
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from install import ROOT, NAMES, install
from check import check, PRIVATE

class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dest = Path(self.temp.name) / "skills"

    def test_symlinks_and_repeat(self):
        install(self.dest)
        install(self.dest)
        for name in NAMES:
            target = self.dest / name
            self.assertTrue(target.is_symlink())
            self.assertEqual(target.resolve(), ROOT / "skills" / name)
        self.assertTrue((self.dest / NAMES[0] / "references/FOUNDATION.md").is_file())

    def test_copy_contains_references(self):
        install(self.dest, copy=True)
        for name in NAMES:
            self.assertFalse((self.dest / name).is_symlink())
            self.assertEqual((self.dest / name / "SKILL.md").read_bytes(),
                             (ROOT / "skills" / name / "SKILL.md").read_bytes())
        self.assertTrue((self.dest / NAMES[0] / "references/DEVICE-SAFETY.md").is_file())

    def test_copied_skills_local_links(self):
        install(self.dest, copy=True)
        for page in self.dest.rglob("*.md"):
            for link in re.findall(r"\]\(([^)\s]+)\)", page.read_text()):
                if "://" in link or link.startswith(("#", "mailto:")):
                    continue
                target = (page.parent / link.split("#", 1)[0]).resolve()
                self.assertTrue(target.is_relative_to(self.dest.resolve()), link)
                self.assertTrue(target.exists(), f"{page.name}: {link}")

    def test_existing_is_preserved_no_partial_install(self):
        existing = self.dest / NAMES[-1]
        existing.mkdir(parents=True)
        marker = existing / "SKILL.md"
        marker.write_text("existing")
        with self.assertRaises(ValueError):
            install(self.dest)
        self.assertEqual(marker.read_text(), "existing")
        self.assertFalse((self.dest / NAMES[0]).exists())

    def test_broken_link_refused(self):
        self.dest.mkdir()
        target = self.dest / NAMES[0]
        target.symlink_to(self.dest / "missing")
        with self.assertRaises(ValueError):
            install(self.dest)
        self.assertTrue(target.is_symlink())

    def test_dry_run_no_write(self):
        install(self.dest, dry_run=True)
        self.assertFalse(self.dest.exists())

    def test_document_checks(self):
        self.assertEqual(check(), [])


class CheckTests(unittest.TestCase):
    def test_private_pattern(self):
        self.assertTrue(PRIVATE.search("see " + "/home" + "/alice/notes"))
        self.assertTrue(PRIVATE.search("person" + "@example.test"))
        self.assertTrue(PRIVATE.search("aa:bb:cc:" + "dd:ee:ff"))
        self.assertTrue(PRIVATE.search("unit " + "1234" + "5678" + "9012" + "3456"))
        self.assertFalse(PRIVATE.search("FM-1 at 360 MHz, 27 keys"))

    def test_private_term_and_orphan_reference_detected(self):
        with tempfile.TemporaryDirectory() as t:
            dst = Path(t) / "kit"
            shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", "private"))
            (dst / "skills" / NAMES[0] / "references" / "EXTRA.md").write_text("# extra\n")
            readme = dst / "README.md"
            private = dst / "private"
            private.mkdir()
            (private / "exclusions.txt").write_text("LOCAL" + "-ONLY-EXAMPLE\n")
            self.assertFalse(any("private data" in e for e in check(dst)))
            readme.write_text(readme.read_text() + "\nlocal-only" + "-example\n")
            errors = check(dst)
            self.assertTrue(any("Orphan reference" in e for e in errors), errors)
            self.assertTrue(any("private data" in e for e in errors), errors)

    def test_broken_link_detected(self):
        with tempfile.TemporaryDirectory() as t:
            dst = Path(t) / "kit"
            shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", "private"))
            readme = dst / "README.md"
            readme.write_text(readme.read_text() + "\n[gone](skills/nope.md)\n")
            self.assertTrue(any("Broken link" in e for e in check(dst)))

if __name__ == "__main__":
    unittest.main()
