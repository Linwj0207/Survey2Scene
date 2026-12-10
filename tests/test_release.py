"""Check release safeguards without reading a private word list."""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "survey2scene"
sys.path.insert(0, str(ROOT / "tools"))
import check_release


class ReleaseTests(unittest.TestCase):
    def test_private_terms(self):
        for name, content in [
            ("README.md", b"Test%20Orchard"),
            ("examples/test orchard/brief.md", b"synthetic"),
        ]:
            with self.subTest(name=name):
                failures = check_release.inspect_entry(name, "100644", content, ["test orchard"])
                self.assertIn("private term", failures)

    def test_invalid_files(self):
        for name, mode, data in [
            ("examples/file.png", "100644", b"hidden"),
            ("README.md", "120000", b"elsewhere"),
            ("README.md", "100644", b"\xff"),
            ("README.md", "100644", b"hidden\x00bytes"),
            ("tools/.cache/file.py", "100644", b"cache"),
            ("README.md", "100644", b"name" + b"@example.invalid"),
            ("README.md", "100644", b"api_key" + b"=made-up-value"),
        ]:
            with self.subTest(name=name, mode=mode, data=data):
                self.assertTrue(check_release.inspect_entry(name, mode, data, []))

    def test_clean_text(self):
        self.assertEqual(check_release.inspect_entry("README.md", "100644", b"Example", []), [])

    def test_reviewed_artwork(self):
        for name in check_release.REVIEWED_PNGS:
            data = (ROOT / name).read_bytes()
            with self.subTest(name=name):
                self.assertEqual(check_release.inspect_entry(name, "100644", data, []), [])
                self.assertTrue(check_release.inspect_entry(name, "100644", data + b"x", []))
                self.assertTrue(check_release.inspect_entry(name, "120000", data, []))
                self.assertTrue(check_release.inspect_entry("brand/extra.png", "100644", data, []))

    def test_private_terms_cover_artwork(self):
        name = "brand/cover.png"
        data = (ROOT / name).read_bytes()
        for term in ("cover.png", "c2pa"):
            with self.subTest(term=term):
                issues = check_release.inspect_entry(name, "100644", data, [term])
                self.assertIn("private term", issues)

    def test_icon_references(self):
        interface = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
        for size in ("small", "large"):
            path = re.search(rf'^  icon_{size}: "([^"]+)"$', interface, re.MULTILINE)
            self.assertIsNotNone(path)
            relative = (SKILL / path.group(1)).resolve().relative_to(ROOT).as_posix()
            self.assertIn(relative, check_release.REVIEWED_PNGS)

    def test_list_must_be_external(self):
        with self.assertRaises(ValueError):
            check_release.read_terms(str(ROOT / "README.md"))

    def test_local_links(self):
        files = [ROOT / "README.md", ROOT / "README.zh-CN.md"]
        for folder in (SKILL, ROOT / "examples"):
            files.extend(folder.rglob("*.md"))
        for doc in files:
            text = doc.read_text(encoding="utf-8")
            self.assertNotIn("\ufffd", text)
            for url in re.findall(r"\]\(([^)]+)\)", text):
                if url.startswith("https://"):
                    continue
                path = (doc.parent / url).resolve()
                with self.subTest(doc=doc.name, url=url):
                    self.assertIn(SKILL if SKILL in doc.parents else ROOT, path.parents)
                    self.assertTrue(path.exists())

    def test_resource_inventory(self):
        guide = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for folder in ("references", "scripts"):
            for item in (SKILL / folder).iterdir():
                if item.is_file():
                    self.assertIn(f"]({folder}/{item.name})", guide)


if __name__ == "__main__":
    unittest.main()
