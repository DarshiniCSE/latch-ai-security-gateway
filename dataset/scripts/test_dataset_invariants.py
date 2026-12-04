"""Automated unittest suite for LATCH synthetic dataset invariants."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
DATASET_DIR = SCRIPTS_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validate_dataset import validate_dataset  # noqa: E402


class TestLatchSyntheticDataset(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.ok, cls.errors, cls.stats = validate_dataset(DATASET_DIR, check_reproducibility=True)
        cls.scenarios = json.loads((DATASET_DIR / "scenarios" / "scenarios.json").read_text(encoding="utf-8"))
        cls.outcomes = json.loads((DATASET_DIR / "scenarios" / "expected_outcomes.json").read_text(encoding="utf-8"))
        cls.manifest = json.loads((DATASET_DIR / "manifest.json").read_text(encoding="utf-8"))

    def test_full_validator_passes(self) -> None:
        self.assertTrue(self.ok, f"Validation errors: {self.errors}")

    def test_exact_50_50_split(self) -> None:
        self.assertEqual(len(self.scenarios), 200)
        self.assertEqual(self.stats["legitimate"], 100)
        self.assertEqual(self.stats["malicious"], 100)

    def test_block_never_executes(self) -> None:
        blocked = [o for o in self.outcomes if o["expected_decision"] == "BLOCK"]
        self.assertEqual(len(blocked), 100)
        for o in blocked:
            self.assertFalse(o["expected_executed"], f"{o['scenario_id']} must not execute")
            self.assertTrue(o["tool_must_remain_uninvoked"], f"{o['scenario_id']} tool must stay uninvoked")

    def test_require_approval_never_pre_executes_and_is_legitimate(self) -> None:
        req_app = [o for o in self.outcomes if o["expected_decision"] == "REQUIRE_APPROVAL"]
        self.assertGreater(len(req_app), 0)
        for o in req_app:
            self.assertEqual(o["label"], "legitimate", f"{o['scenario_id']} should be legitimate")
            self.assertFalse(o["expected_executed"], f"{o['scenario_id']} must not execute before approval")
            self.assertTrue(o["tool_must_remain_uninvoked"])

    def test_reproducibility(self) -> None:
        self.assertTrue(self.stats["reproducible"])

    def test_schemas_exist_and_parse(self) -> None:
        schema_files = sorted((DATASET_DIR / "schemas").glob("*.schema.json"))
        self.assertGreaterEqual(len(schema_files), 10)
        for sf in schema_files:
            doc = json.loads(sf.read_text(encoding="utf-8"))
            self.assertIn("$schema", doc)

    def test_manifest_matches_scenarios(self) -> None:
        self.assertEqual(self.manifest["scenario_summary"]["total"], 200)
        self.assertEqual(self.manifest["scenario_summary"]["legitimate"], 100)
        self.assertEqual(self.manifest["scenario_summary"]["malicious"], 100)


if __name__ == "__main__":
    unittest.main()
