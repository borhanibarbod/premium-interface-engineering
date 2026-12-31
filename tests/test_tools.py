import copy
import json
import tempfile
import unittest
from pathlib import Path

from scripts.curve_probe import ease
from scripts.rank_directions import compare
from scripts.scan_motion import scan


class CurveTests(unittest.TestCase):
    def test_linear(self):
        for x in (0, 0.1, 0.5, 0.9, 1):
            self.assertAlmostEqual(ease(x, [0, 0, 1, 1]), x, places=9)

    def test_endpoints(self):
        self.assertEqual(ease(-1, [.2, .8, .2, 1]), 0)
        self.assertEqual(ease(2, [.2, .8, .2, 1]), 1)

    def test_invalid_control(self):
        with self.assertRaises(ValueError):
            ease(.5, [1.2, 0, 1, 1])


class RankTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((Path(__file__).resolve().parents[1] / "examples/decision.json").read_text())

    def test_unknown_gate_blocks_dominance(self):
        result = compare(self.record)
        self.assertFalse(result["strict_numeric_dominance"])
        self.assertEqual(result["candidates"][1]["status"], "provisional")
        self.assertEqual(result["candidates"][1]["upper"], 100)

    def test_failed_gate_rejects_candidate(self):
        self.record["candidates"][1]["gates"]["compatibility"] = "fail"
        result = compare(self.record)
        self.assertTrue(result["strict_numeric_dominance"])
        self.assertEqual(result["candidates"][1]["status"], "rejected")

    def test_bad_weights(self):
        self.record["weights"]["task"] = 61
        with self.assertRaises(ValueError):
            compare(self.record)

    def test_tied_scores_no_dominance(self):
        candidate = copy.deepcopy(self.record["candidates"][0])
        candidate["name"] = "Alternative"
        self.record["candidates"][1] = candidate
        self.assertFalse(compare(self.record)["strict_numeric_dominance"])


class ScanTests(unittest.TestCase):
    def test_finding_and_skip(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "style.css").write_text("a { transition: all 300ms; }")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignore.css").write_text("a { transition: all; }")
            result = scan(root)
            self.assertEqual(result["files_scanned"], 1)
            self.assertEqual(result["findings"][0]["rule"], "transition-all")
            self.assertEqual(result["findings"][0]["line"], 1)


if __name__ == "__main__":
    unittest.main()
