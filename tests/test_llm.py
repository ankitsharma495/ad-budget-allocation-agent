"""LLM layer tests with a mocked transport -- no real API is ever called."""
import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ad_budget_agent.adapters import DataStore                 # noqa: E402
from ad_budget_agent.engine import build_plan, run_agent       # noqa: E402
from ad_budget_agent.evaluator import write_reports            # noqa: E402
from ad_budget_agent.fixtures import generate_fixtures         # noqa: E402
from ad_budget_agent.llm import (LLMClient, LLMConfig,        # noqa: E402
                                 LLMConfigError, LLMError,
                                 validate_schema)
from ad_budget_agent.llm_agent import (ENRICHMENT_SCHEMA,      # noqa: E402
                                       enrich_plan, enrich_plans_batch,
                                       llm_evaluate, select_sample)
from ad_budget_agent.tools import AgentTools                   # noqa: E402


def openai_body(obj, in_tok=100, out_tok=50):
    return json.dumps({
        "model": "some-provider/actual-model:free",
        "choices": [{"message": {"content": json.dumps(obj)}}],
        "usage": {"prompt_tokens": in_tok,
                  "completion_tokens": out_tok}}).encode()


def anthropic_body(obj, in_tok=80, out_tok=40):
    return json.dumps({
        "content": [{"type": "text", "text": json.dumps(obj)}],
        "usage": {"input_tokens": in_tok,
                  "output_tokens": out_tok}}).encode()


class FakeTransport:
    """Queue of (status, headers, body); records every request."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []

    def __call__(self, url, headers, payload, timeout):
        self.requests.append((url, headers, payload))
        if not self.responses:
            raise AssertionError("unexpected extra LLM call")
        return self.responses.pop(0)


def config(tmp, **kw):
    base = dict(provider="groq", model="test-model", api_key="test-key",
                base_url="https://example.invalid/v1", kind="openai",
                cache_dir=str(Path(tmp) / "cache"),
                input_cost_per_1m=1.0, output_cost_per_1m=2.0)
    base.update(kw)
    return LLMConfig(**base)


GOOD = {
    "creative_assessment": "Funded creative is coherent with the brief.",
    "creative_recommendations": [],
    "comparison_interpretation": "",
    "rationale": "Fund the placement that meets the secondary limit.",
    "what_would_change": ["Pending evidence settling inside the limit "
                          "would justify re-ranking."],
    "review": {"verdict": "agree", "confidence": "high", "concerns": []},
    "evidence_claims": [],
}


class ConfigAndClient(unittest.TestCase):
    def test_no_key_clear_error(self):
        with self.assertRaises(LLMConfigError) as ctx:
            LLMConfig.from_env({"LLM_PROVIDER": "groq"})
        self.assertIn("GROQ_API_KEY", str(ctx.exception))
        cfg = LLMConfig.from_env({"LLM_PROVIDER": "groq",
                                  "GROQ_API_KEY": "k"})
        self.assertEqual(cfg.base_url, "https://api.groq.com/openai/v1")
        self.assertEqual(cfg.model, "openai/gpt-oss-120b")
        self.assertEqual((cfg.input_cost_per_1m, cfg.output_cost_per_1m),
                         (0.15, 0.60))
        priced = LLMConfig.from_env(
            {"LLM_PROVIDER": "groq", "GROQ_API_KEY": "k",
             "LLM_INPUT_COST_PER_1M": "9"})
        self.assertEqual(priced.input_cost_per_1m, 9.0)  # env overrides
        cfg = LLMConfig.from_env({"LLM_PROVIDER": "openrouter",
                                  "OPENROUTER_API_KEY": "k"})
        self.assertEqual(cfg.base_url, "https://openrouter.ai/api/v1")
        self.assertEqual(cfg.model, "openrouter/free")
        self.assertEqual(cfg.requests_per_minute, 20.0)
        cfg = LLMConfig.from_env({"LLM_PROVIDER": "anthropic",
                                  "LLM_API_KEY": "k",
                                  "LLM_MODEL": "m"})
        self.assertEqual(cfg.kind, "anthropic")

    def test_openai_compatible_parse_usage_cost(self):
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, openai_body(GOOD))])
            client = LLMClient(config(tmp), transport=transport,
                               sleep=lambda s: None)
            out = client.chat_json("sys", "user", ENRICHMENT_SCHEMA,
                                   "enrichment")
            self.assertEqual(out["review"]["verdict"], "agree")
            url, headers, payload = transport.requests[0]
            self.assertTrue(url.endswith("/chat/completions"))
            self.assertEqual(headers["Authorization"], "Bearer test-key")
            # Groq/Cloudflare rejects urllib's default UA (403 error 1010)
            self.assertIn("groq-python/", headers["User-Agent"])
            self.assertEqual(payload["response_format"],
                             {"type": "json_object"})
            self.assertEqual(client.usage.input_tokens, 100)
            self.assertEqual(client.usage.output_tokens, 50)
            # 100/1e6*$1 + 50/1e6*$2
            self.assertAlmostEqual(client.usage.cost_usd, 0.0002)
            self.assertEqual(client.models_returned,
                             ["some-provider/actual-model:free"])
            self.assertEqual(client.summary()["models_returned"],
                             ["some-provider/actual-model:free"])

    def test_anthropic_parse(self):
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, anthropic_body(GOOD))])
            client = LLMClient(
                config(tmp, provider="anthropic", kind="anthropic",
                       base_url="https://api.anthropic.com"),
                transport=transport, sleep=lambda s: None)
            out = client.chat_json("sys", "user", ENRICHMENT_SCHEMA)
            self.assertEqual(out["rationale"], GOOD["rationale"])
            url, headers, payload = transport.requests[0]
            self.assertTrue(url.endswith("/v1/messages"))
            self.assertEqual(headers["x-api-key"], "test-key")
            self.assertEqual(payload["system"], "sys")
            self.assertEqual(client.usage.input_tokens, 80)

    def test_schema_retry_then_success(self):
        bad = {"rationale": "missing the rest"}
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, openai_body(bad)),
                                       (200, {}, openai_body(GOOD))])
            client = LLMClient(config(tmp), transport=transport,
                               sleep=lambda s: None)
            out = client.chat_json("sys", "user", ENRICHMENT_SCHEMA)
            self.assertEqual(out["review"]["confidence"], "high")
            self.assertEqual(len(transport.requests), 2)
            retry_prompt = transport.requests[1][2]["messages"][1]["content"]
            self.assertIn("previous reply was invalid", retry_prompt)

    def test_schema_retry_exhausted_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, openai_body({}))] * 3)
            client = LLMClient(config(tmp), transport=transport,
                               sleep=lambda s: None)
            with self.assertRaises(LLMError):
                client.chat_json("sys", "user", ENRICHMENT_SCHEMA)
            self.assertEqual(client.usage.failures, 1)

    def test_cache_hit_no_second_network_call(self):
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, openai_body(GOOD))])
            client = LLMClient(config(tmp), transport=transport,
                               sleep=lambda s: None)
            first = client.chat_json("sys", "user", ENRICHMENT_SCHEMA,
                                     "enrichment")
            second = client.chat_json("sys", "user", ENRICHMENT_SCHEMA,
                                      "enrichment")
            self.assertEqual(first, second)
            self.assertEqual(len(transport.requests), 1)
            self.assertEqual(client.usage.cache_hits, 1)
            self.assertEqual(client.usage.calls, 2)
            # billed tokens counted once
            self.assertEqual(client.usage.input_tokens, 100)

    def test_rate_limit_backoff(self):
        sleeps = []
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([
                (429, {"Retry-After": "7"}, b"slow down"),
                (503, {}, b"unavailable"),
                (200, {}, openai_body(GOOD))])
            client = LLMClient(config(tmp), transport=transport,
                               sleep=sleeps.append)
            client.chat_json("sys", "user", ENRICHMENT_SCHEMA)
            self.assertEqual(sleeps, [7.0, 2.0])
            self.assertEqual(client.usage.network_calls, 3)

    def test_validate_schema_subset(self):
        schema = {"type": "object", "additionalProperties": False,
                  "required": ["a"],
                  "properties": {"a": {"type": "integer", "minimum": 1}}}
        self.assertEqual(validate_schema({"a": 2}, schema), [])
        self.assertTrue(validate_schema({"a": 0, "b": 1}, schema))
        self.assertTrue(validate_schema({}, schema))


class EnrichmentGuardrail(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.data = generate_fixtures(Path(cls.tmp.name) / "data")
        cls.store = DataStore(cls.data)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def _plan(self, case="demo_01"):
        req = next(r for r in self.store.requests if r.case_id == case)
        return build_plan(self.store, req, AgentTools(self.store))

    def _client(self, responses):
        # cache off here: identical evidence across tests must not hit
        # a previous test's cached response
        return LLMClient(config(self.tmp.name, cache_dir=None),
                         transport=FakeTransport(responses),
                         sleep=lambda s: None)

    def test_enrichment_preserves_allocations_and_metrics(self):
        plan = self._plan()
        before = (json.dumps(plan["allocations"], sort_keys=True),
                  plan["unallocated_budget_usd"],
                  json.dumps(plan["decision_metrics"], sort_keys=True))
        client = self._client([(200, {}, openai_body(GOOD))])
        summary = enrich_plan(self.store, plan, client,
                              AgentTools(self.store))
        after = (json.dumps(plan["allocations"], sort_keys=True),
                 plan["unallocated_budget_usd"],
                 json.dumps(plan["decision_metrics"], sort_keys=True))
        self.assertEqual(before, after)
        self.assertEqual(summary["status"], "enriched")
        self.assertIn("What would change this plan", plan["rationale"])
        self.assertEqual(summary["review"]["verdict"], "agree")

    def test_invented_number_and_id_rejected(self):
        plan = self._plan()
        deterministic_rationale = plan["rationale"]
        evil = dict(GOOD)
        evil["rationale"] = ("Fund ad_invented with $987654 because "
                             "returns will be 0.01%.")
        evil["evidence_claims"] = [
            {"source_id": "delivery_invented", "detail": "trust me"}]
        client = self._client([(200, {}, openai_body(evil))])
        summary = enrich_plan(self.store, plan, client,
                              AgentTools(self.store))
        self.assertEqual(plan["rationale"], deterministic_rationale)
        self.assertIn("rationale", summary["rejected_sections"])
        self.assertIn("evidence_claims", summary["rejected_sections"])
        self.assertEqual(summary["status"], "partially_enriched")

    def test_llm_failure_falls_back(self):
        plan = self._plan()
        deterministic = (plan["rationale"],
                         json.dumps(plan["allocations"], sort_keys=True))
        client = self._client([(500, {}, b"boom")] * 4)
        summary = enrich_plan(self.store, plan, client,
                              AgentTools(self.store))
        self.assertEqual(summary["status"], "fallback")
        self.assertIsNotNone(summary["error"])
        self.assertEqual((plan["rationale"],
                          json.dumps(plan["allocations"], sort_keys=True)),
                         deterministic)

    def test_run_agent_with_mock_llm_allocations_unchanged(self):
        tmp = Path(self.tmp.name)
        det_out, llm_out = tmp / "det.csv", tmp / "llm.csv"
        run_agent(self.data, det_out)
        batch = {"results": [{"case_id": f"demo_{i:02d}", **GOOD}
                             for i in range(1, 13)]}
        client = self._client([(200, {}, openai_body(batch))])
        run_agent(self.data, llm_out, llm_client=client)
        det = {r["case_id"]: r for r in csv.DictReader(det_out.open())}
        llm = {r["case_id"]: r for r in csv.DictReader(llm_out.open())}
        for case_id in det:
            for col in ("allocations_json", "unallocated_budget_usd",
                        "decision_metrics_json"):
                self.assertEqual(det[case_id][col], llm[case_id][col],
                                 f"{case_id} {col} changed under LLM")
        self.assertEqual(client.usage.calls, 1)  # 12 cases, 1 batch call

    def test_llm_evaluator_and_report_merge(self):
        plan = self._plan()
        verdict = {"verdict": "PASS", "evidence_score": 5,
                   "reasoning_score": 4, "constraints_score": 5,
                   "concerns": []}
        client = self._client([(200, {}, openai_body(
            {"results": [{"case_id": "demo_01", **verdict}]}))])
        verdicts = llm_evaluate(self.store, [plan], client, sample="all",
                                tools=AgentTools(self.store))
        self.assertEqual(verdicts["demo_01"]["verdict"], "PASS")
        self.assertEqual(select_sample([f"c{i}" for i in range(500)],
                                       "sample").__len__(), 37)
        result = {"rows": 1, "global_checks": {"header_exact": True},
                  "verdicts": [{"case_id": "demo_01", "verdict": "PASS",
                                "problems": [], "steps": ["evidence: ok"]}]}
        eval_path = Path(self.tmp.name) / "evaluation.md"
        usage_path = Path(self.tmp.name) / "usage_report.md"
        write_reports(result, eval_path, usage_path, requests=500,
                      llm_usage=client.summary(), llm_verdicts=verdicts)
        evaluation = eval_path.read_text()
        usage = usage_path.read_text()
        self.assertIn("LLM evaluator (sampled, advisory)", evaluation)
        self.assertIn("demo_01: LLM PASS", evaluation)
        self.assertIn("groq | test-model | 1 |", usage)
        self.assertIn("Total model calls: 1", usage)

    def test_batch_missing_case_fallback_and_per_case_cache(self):
        plans = [self._plan("demo_01"), self._plan("demo_02"),
                 self._plan("demo_03")]
        # batch response omits demo_02 -> per-case fallback, others enriched
        batch = {"results": [{"case_id": "demo_01", **GOOD},
                             {"case_id": "demo_03", **GOOD}]}
        cache_dir = str(Path(self.tmp.name) / "batch-cache")
        client = LLMClient(config(self.tmp.name, cache_dir=cache_dir),
                           transport=FakeTransport(
                               [(200, {}, openai_body(batch))]),
                           sleep=lambda s: None)
        summaries = enrich_plans_batch(self.store, plans, client,
                                       batch_size=20,
                                       tools=AgentTools(self.store))
        self.assertEqual(client.usage.calls, 1)
        self.assertEqual([s["status"] for s in summaries],
                         ["enriched", "fallback", "enriched"])
        self.assertIn("missing", summaries[1]["error"])
        # second run: demo_01/demo_03 from per-case cache, only demo_02 sent
        plans2 = [self._plan("demo_01"), self._plan("demo_02"),
                  self._plan("demo_03")]
        batch2 = {"results": [{"case_id": "demo_02", **GOOD}]}
        transport2 = FakeTransport([(200, {}, openai_body(batch2))])
        client2 = LLMClient(config(self.tmp.name, cache_dir=cache_dir),
                            transport=transport2, sleep=lambda s: None)
        summaries2 = enrich_plans_batch(self.store, plans2, client2,
                                        batch_size=20,
                                        tools=AgentTools(self.store))
        self.assertEqual([s["status"] for s in summaries2],
                         ["enriched"] * 3)
        self.assertEqual(len(transport2.requests), 1)
        self.assertEqual(client2.usage.cache_hits, 2)
        sent = transport2.requests[0][2]["messages"][1]["content"]
        self.assertIn("demo_02", sent)
        self.assertNotIn('"case_id": "demo_01"', sent)

    def test_rpm_pacing(self):
        sleeps = []
        with tempfile.TemporaryDirectory() as tmp:
            transport = FakeTransport([(200, {}, openai_body(GOOD)),
                                       (200, {}, openai_body(GOOD))])
            client = LLMClient(
                config(tmp, cache_dir=None, requests_per_minute=20.0),
                transport=transport, sleep=sleeps.append)
            client.chat_json("sys", "one", ENRICHMENT_SCHEMA)
            client.chat_json("sys", "two", ENRICHMENT_SCHEMA)
            # 20/min -> ~3s spacing before the second call
            self.assertEqual(len(sleeps), 1)
            self.assertGreater(sleeps[0], 2.5)
            self.assertLessEqual(sleeps[0], 3.0)


if __name__ == "__main__":
    unittest.main()
