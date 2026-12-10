"""Exercise the two command-line checks with synthetic files only."""

import csv
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "survey2scene" / "scripts"
SAMPLE = ROOT / "examples" / "industrial-campus" / "checkpoints.csv"
sys.path.insert(0, str(SCRIPTS))
import check_points


def run_tool(name, *args):
    return subprocess.run(
        [sys.executable, "-B", str(SCRIPTS / name), *map(str, args)],
        capture_output=True, text=True,
    )


def table(*rows):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(check_points.HEADER)
    writer.writerows(rows)
    stream.seek(0)
    return stream


class RegistrationTests(unittest.TestCase):
    def test_example(self):
        result = run_tool("check_points.py", SAMPLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        stats = json.loads(result.stdout)
        self.assertEqual(stats["controls_excluded"], 4)
        self.assertEqual(stats["horizontal"], dict(
            count=4, rmse_m=0.193649, max_abs_m=0.3, worst_id="Roof"))
        self.assertEqual(stats["vertical"], dict(
            count=3, rmse_m=0.046904, max_abs_m=0.07, worst_id="Roof"))
        self.assertEqual(stats["residuals"][1]["dh_m"], -0.07)

    def test_no_heights_or_fit_residuals_in_summary(self):
        stats = check_points.calculate(table(
            ["A", "control", 0, 0, 0, 100, 200, 300],
            ["B", "check", 0, 0, "", -3, 4, ""],
        ))
        self.assertEqual(stats["horizontal"]["rmse_m"], 5)
        self.assertEqual(stats["vertical"]["count"], 0)
        self.assertIsNone(stats["vertical"]["rmse_m"])

    def test_invalid_points(self):
        good = ["P", "check", 0, 0, 0, 1, 2, 3]
        cases = [
            [], [good, good], [["bad", "check"]],
            [["P", "control", 0, 0, 0, 1, 2, 3]],
            [["P", "check", 0, 0, "", 1, 2, 3]],
            [["P", "check", 0, "nan", 0, 1, 2, 3]],
            [["P", "check", 0, 0, 0, "inf", 2, 3]],
            [["P", "other", 0, 0, 0, 1, 2, 3]],
        ]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                check_points.calculate(table(*rows))

    def test_bad_header(self):
        with self.assertRaises(ValueError):
            check_points.calculate(io.StringIO("bad,header\n"))


@unittest.skipUnless(Image, "Install Pillow to test image comparisons")
class MaskTests(unittest.TestCase):
    black = bytes([0, 0, 0, 255])
    red = bytes([255, 0, 0, 255])
    clear = bytes([0, 0, 0, 0])

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def compare(self, pixels, mask=b"\xff\x00", **save_options):
        paths = [self.root / f"{n}.png" for n in range(3)]
        Image.frombytes("RGBA", (2, 1), self.black * 2).save(paths[0])
        Image.frombytes("RGBA", (2, 1), pixels).save(paths[1], **save_options)
        Image.frombytes("L", (len(mask), 1), mask).save(paths[2])
        before = [p.read_bytes() for p in paths]
        result = run_tool("check_edit_mask.py", *paths)
        self.assertEqual([p.read_bytes() for p in paths], before)
        return result

    def test_selected_pixel(self):
        result = self.compare(self.red + self.black)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("inside=1, outside=0", result.stdout)

    def test_protected_rgb_and_alpha(self):
        for change in (self.red, self.clear):
            with self.subTest(change=change):
                result = self.compare(self.red + change)
                self.assertEqual(result.returncode, 1)
                self.assertIn("inside=1, outside=1", result.stdout)
                self.assertIn("(1, 0, 2, 1)", result.stdout)

    def test_no_change(self):
        self.assertEqual(self.compare(self.black * 2).returncode, 1)

    def test_bad_mask_or_size(self):
        for mask in (b"\xff\x01", b"\xff\xff", b"\x00\x00", b"\xff"):
            with self.subTest(mask=mask):
                self.assertEqual(self.compare(self.red + self.black, mask).returncode, 2)

    def test_mismatched_profiles(self):
        result = self.compare(self.red + self.black, icc_profile=b"synthetic-profile")
        self.assertEqual(result.returncode, 2)
        self.assertIn("ICC", result.stderr)


if __name__ == "__main__":
    unittest.main()
