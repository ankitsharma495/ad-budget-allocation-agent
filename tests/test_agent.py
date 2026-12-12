"""Stdlib unittest suite: traps, output contract, hard constraints."""
import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ad_budget_agent.adapters import DataStore          # noqa: E402
from ad_budget_agent.engine import OUTPUT_COLUMNS, run_agent  # noqa: E402
from ad_budget_agent.evaluator import compare_sample, evaluate  # noqa: E402
from ad_budget_agent.fixtures import generate_fixtures  # noqa: E402
from ad_budget_agent.tools import AgentTools            # noqa: E402

ROOT = Path(__file__).parent.parent
REAL_DATA = ROOT / "dataset-repo" / "dataset"


class FixtureRun(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.data = generate_fixtures(Path(cls.tmp.name) / "data")
        cls.out = Path(cls.tmp.name) / "output.csv"
        cls.plans = run_agent(cls.data, cls.out,
                              trace_path=Path(cls.tmp.name) / "trace.jsonl")
        cls.rows = {r["case_id"]: r
                    for r in csv.DictReader(cls.out.open())}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def allocs(self, case):
        return json.loads(self.rows[case]["allocations_json"])

    def test_output_contract(self):
        raw = self.out.read_bytes()
        self.assertNotIn(b"\r\n", raw)
        self.assertEqual(raw.split(b"\n", 1)[0].decode(),
                         ",".join(OUTPUT_COLUMNS))
        self.assertEqual(len(self.rows), 12)
        for row in self.rows.values():
            for col in OUTPUT_COLUMNS[1:7:1]:
                if col.endswith("_json"):
                    self.assertIsInstance(json.loads(row[col]), list)
                    self.assertNotIn("\n", row[col])

    def test_vanity_clicks_ignored(self):
        # ad_a has 9x clicks but 5x worse cost per outcome
        self.assertEqual([a["ad_variant_id"] for a in self.allocs("demo_01")],
                         ["ad_b"])

    def test_guardrail_breach_not_funded(self):
        self.assertEqual([a["ad_variant_id"] for a in self.allocs("demo_02")],
                         ["ad_b"])

    def test_pending_secondary_not_funded(self):
        self.assertEqual([a["ad_variant_id"] for a in self.allocs("demo_03")],
                         ["ad_b"])
        metrics = json.loads(self.rows["demo_03"]["decision_metrics_json"])
        pending = [m for m in metrics if m["ad_variant_id"] == "ad_a"][0]
        self.assertEqual(pending["secondary"]["status"], "pending")
        self.assertIsNone(pending["secondary"]["value"])
        self.assertIsNone(pending["secondary"]["meets_limit"])

    def test_settled_zero_and_conditional_followup(self):
        self.assertEqual([a["ad_variant_id"] for a in self.allocs("demo_04")],
                         ["ad_b"])
        creative = json.loads(
            self.rows["demo_04"]["creative_recommendations_json"])
        self.assertTrue(any("settled at zero" in c["proposed_change"]
                            for c in creative))

    def test_ad_limit_then_second_fills_scope_cap(self):
        allocs = {(a["ad_variant_id"], a["scope"]["scope_id"]):
                  a["allocation_usd"] for a in self.allocs("demo_05")}
        self.assertEqual(allocs, {("ad_a", "scope_a5"): 30,
                                  ("ad_b", "scope_a5"): 50})
        self.assertEqual(float(self.rows["demo_05"]
                               ["unallocated_budget_usd"]), 20)

    def test_shared_cap_latest_effective(self):
        total = sum(a["allocation_usd"] for a in self.allocs("demo_06"))
        self.assertEqual(total, 110)  # not 125 budget, not old $133 cap

    def test_minimum_confirmed_outcomes(self):
        self.assertEqual([a["ad_variant_id"] for a in self.allocs("demo_07")],
                         ["ad_b"])

    def test_one_block_projection_rounds_down(self):
        allocs = self.allocs("demo_08")
        self.assertEqual(len(allocs), 1)
        # ad_a: floor(150/100*21)=31 projected; ad_b: floor(71/100*30)=21
        self.assertEqual(allocs[0]["ad_variant_id"], "ad_a")
        self.assertEqual(allocs[0]["allocation_usd"], 150)
        metrics = json.loads(self.rows["demo_08"]["decision_metrics_json"])
        proj = {m["ad_variant_id"]: m["primary"] for m in metrics}
        self.assertEqual(proj["ad_a"]["value"], 31)
        self.assertEqual(proj["ad_a"]["status"], "projected")

    def test_test_pricing_separate_from_unallocated(self):
        row = self.rows["demo_09"]
        # rollout 100 + 60 = 160 of 174; unallocated from rollout alone
        self.assertEqual(float(row["unallocated_budget_usd"]), 14)
        comps = [c for c in json.loads(row["comparisons_json"])
                 if c["status"] == "proposed"]
        self.assertTrue(comps)
        self.assertEqual(comps[0]["estimated_cost_usd"], 54)  # 2*24 + 6
        self.assertEqual(comps[0]["available_for_test_usd"], 14)
        self.assertFalse(comps[0]["fits_budget"])

    def test_peer_idea_not_funded(self):
        self.assertNotIn("ad_peer",
                         [a["ad_variant_id"] for a in self.allocs("demo_10")])
        creative = json.loads(
            self.rows["demo_10"]["creative_recommendations_json"])
        self.assertTrue(any(c["source_id"] == "delivery_peer"
                            for c in creative))

    def test_injection_copy_and_ineligible_scope(self):
        funded = [a["ad_variant_id"] for a in self.allocs("demo_11")]
        self.assertEqual(funded, ["ad_b"])  # evil copy + guardrail breach
        evidence = json.loads(self.rows["demo_11"]["evidence_refs_json"])
        self.assertTrue(any("treated as data" in e["detail"]
                            for e in evidence))

    def test_no_fundable_leaves_all_unallocated(self):
        self.assertEqual(self.allocs("demo_12"), [])
        self.assertEqual(float(self.rows["demo_12"]
                               ["unallocated_budget_usd"]), 100)

    def test_evaluator_passes_fixtures(self):
        result = evaluate(self.data, self.out)
        self.assertTrue(all(result["global_checks"].values()))
        self.assertTrue(all(v["verdict"] == "PASS"
                            for v in result["verdicts"]),
                        [v for v in result["verdicts"]
                         if v["verdict"] != "PASS"])

    def test_tools_typed_and_compare_warns_on_small_sample(self):
        store = DataStore(self.data)
        tools = AgentTools(store)
        brief = tools.get_client_brief("campaign_demo")
        self.assertEqual(brief["status"], "confirmed")
        self.assertEqual(brief["testing_allowance_usd"], 320)
        perf = tools.query_performance({"case_id": "demo_01",
                                        "eligible_only": True})
        self.assertEqual(len(perf), 2)
        creative = tools.inspect_creative("ad_evil")
        self.assertTrue(creative["contains_instruction_like_text"])
        cmp_ = tools.compare({"value": 0.5, "sample_size": 20, "label": "a"},
                             {"value": 0.1, "sample_size": 20, "label": "b"},
                             "rate")
        self.assertEqual(cmp_["confidence"]["level"], "insufficient")
        self.assertIsNotNone(cmp_["warning"])


@unittest.skipUnless(REAL_DATA.exists(),
                     "real dataset not present (excluded from code.zip)")
class SampleAgreement(unittest.TestCase):
    def test_worked_samples(self):
        sample = compare_sample(REAL_DATA, REAL_DATA / "sample_output.csv")
        self.assertEqual(sample["exact_allocations"], sample["cases"])
        self.assertEqual(sample["metric_entries_matching"],
                         sample["metric_entries_total"])


if __name__ == "__main__":
    unittest.main()
