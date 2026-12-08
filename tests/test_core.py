import json
import tempfile
import unittest
from pathlib import Path

from evalguard.core import compare, reliability_suite, retry_tool, run, score_case


ROOT = Path(__file__).resolve().parents[1]


class EvalGuardTests(unittest.TestCase):
    def test_offline_regression_and_security(self):
        cases = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
        before = json.loads((ROOT / "data/baseline.json").read_text(encoding="utf-8"))
        after = json.loads((ROOT / "data/candidate.json").read_text(encoding="utf-8"))
        report = compare(cases, before, after)
        self.assertEqual(report["baseline"]["passed"], 4)
        self.assertEqual(report["candidate"]["passed"], 5)
        self.assertEqual(report["fixed"], ["inject1"])
        self.assertTrue(report["gate_passed"])
        after["solar"] = {"answer": "wrong", "quote": "photovoltaic cells"}
        self.assertEqual(compare(cases, before, after)["new_regressions"], ["solar"])

    def test_tampered_citation_is_rejected(self):
        case = {"id": "a", "category": "grounding", "source": "The sky is blue.",
                "expected": "blue", "quote": "blue"}
        self.assertFalse(score_case(case, {"answer": "blue", "quote": "red"})["passed"])

    def test_retry_reliability(self):
        report = reliability_suite()
        self.assertEqual((report["success"], report["total"]), (3, 4))
        with self.assertRaises(ValueError):
            retry_tool(lambda: None, 0)

    def test_report_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = run(ROOT / "data/cases.json", ROOT / "data/baseline.json",
                         ROOT / "data/candidate.json", Path(tmp))
            self.assertTrue(report["gate_passed"])
            self.assertTrue((Path(tmp) / "report.json").exists())
            self.assertIn("canned fixtures", (Path(tmp) / "report.md").read_text())


if __name__ == "__main__":
    unittest.main()
