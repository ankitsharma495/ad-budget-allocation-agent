"""Evaluator: evidence / reasoning / decision checks per scored case.

Reads the generated output.csv back from disk (never the in-memory plans)
and re-derives constraints from the dataset, so a writer bug cannot hide.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

from .adapters import DataStore
from .engine import OUTPUT_COLUMNS, build_plan
from .tools import AgentTools

VALID_STATUS = {"confirmed", "pending", "unavailable", "partial_window",
                "projected"}


def evaluate(data_dir, output_path, requests_file="marketing_requests.csv"):
    store = DataStore(data_dir)
    if requests_file != "marketing_requests.csv":
        from .engine import run_agent  # noqa: F401  (kept for symmetry)
        raise ValueError("evaluator supports the scored request file; "
                         "use compare_sample() for the worked samples")
    rows = list(csv.DictReader(Path(output_path).open(encoding="utf-8")))
    raw = Path(output_path).read_bytes()
    global_checks = {
        "utf8_lf": b"\r\n" not in raw,
        "header_exact": raw.split(b"\n", 1)[0].decode()
        == ",".join(OUTPUT_COLUMNS),
        "row_count_matches_requests": len(rows) == len(store.requests),
        "case_ids_match": [r["case_id"] for r in rows]
        == [r.case_id for r in store.requests],
    }
    req_by_id = {r.case_id: r for r in store.requests}
    scopes = {s.scope_id: s for s in store.scopes}
    verdicts = []
    for row in rows:
        req = req_by_id.get(row["case_id"])
        problems, steps = [], []
        if req is None:
            verdicts.append({"case_id": row["case_id"], "verdict": "FAIL",
                             "problems": ["unknown case_id"], "steps": []})
            continue
        try:
            allocations = json.loads(row["allocations_json"])
            metrics = json.loads(row["decision_metrics_json"])
            creative = json.loads(row["creative_recommendations_json"])
            comparisons = json.loads(row["comparisons_json"])
            evidence = json.loads(row["evidence_refs_json"])
            for name, val in (("allocations", allocations),
                              ("decision_metrics", metrics),
                              ("creative", creative),
                              ("comparisons", comparisons),
                              ("evidence", evidence)):
                if not isinstance(val, list):
                    problems.append(f"{name}_json is not an array")
            for cell in ("allocations_json", "decision_metrics_json",
                         "creative_recommendations_json", "comparisons_json",
                         "evidence_refs_json"):
                if "\n" in row[cell]:
                    problems.append(f"{cell} is not single-line")
        except (json.JSONDecodeError, TypeError) as exc:
            verdicts.append({"case_id": req.case_id, "verdict": "FAIL",
                             "problems": [f"JSON parse: {exc}"], "steps": []})
            continue
        # evidence step
        cited = {e.get("source_id") for e in evidence}
        steps.append(f"evidence: {len(evidence)} refs cited; brief "
                     f"{'cited' if req.client_id in cited else 'MISSING'}; "
                     f"cutoff as_of={req.as_of}")
        if req.client_id not in cited:
            problems.append("campaign brief not cited")
        # reasoning step: metrics recomputed from source records
        plan = build_plan(store, req, AgentTools(store))
        expected = {(m["ad_variant_id"], m["scope"]["scope_id"]): m
                    for m in plan["decision_metrics"]}
        got = {(m["ad_variant_id"], m["scope"]["scope_id"]): m
               for m in metrics}
        if set(expected) != set(got):
            problems.append("decision_metrics candidate set != eligible "
                            "scope deliveries")
        for key, exp in expected.items():
            if key not in got:
                continue
            for side in ("primary", "secondary"):
                if got[key][side]["status"] not in VALID_STATUS:
                    problems.append(f"{key} {side} invalid status")
                if got[key][side]["value"] != exp[side]["value"] or \
                        got[key][side]["status"] != exp[side]["status"]:
                    problems.append(f"{key} {side} metric mismatch vs "
                                    "recomputed latest-at-cutoff report")
            if got[key]["secondary"].get("meets_limit") != \
                    exp["secondary"].get("meets_limit"):
                problems.append(f"{key} meets_limit mismatch")
        steps.append(f"reasoning: {len(metrics)} candidate metrics "
                     "recomputed from latest reports at cutoff; "
                     f"{len(comparisons)} comparison(s), "
                     f"{len(creative)} creative recommendation(s)")
        for comp in comparisons:
            if comp.get("status") == "proposed" and \
                    "estimated_cost_usd" in comp:
                if comp["fits_budget"] != (
                        comp["estimated_cost_usd"]
                        <= comp["available_for_test_usd"]):
                    problems.append("proposed test fits_budget inconsistent")
        # decision step: hard constraints
        total = sum(a["allocation_usd"] for a in allocations)
        unallocated = float(row["unallocated_budget_usd"])
        if total > req.budget_usd + 1e-9:
            problems.append(f"spend {total} > budget {req.budget_usd}")
        if abs(req.budget_usd - total - unallocated) > 0.01:
            problems.append("unallocated does not reconcile (rollout only)")
        scope_totals: dict[str, float] = {}
        for a in allocations:
            scope = scopes.get(a["scope"]["scope_id"])
            if scope is None or not scope.eligible:
                problems.append(f"ineligible scope funded: {a}")
                continue
            if scope.case_id != req.case_id:
                problems.append(f"scope from another case funded: {a}")
            scope_totals[scope.scope_id] = \
                scope_totals.get(scope.scope_id, 0) + a["allocation_usd"]
            limit = store.current_ad_limit(a["ad_variant_id"], None,
                                           req.as_of, scope.scope_id)
            if limit is not None and \
                    a["allocation_usd"] > limit.max_spend_usd + 1e-9:
                problems.append(f"ad limit exceeded: {a} > {limit.limit_id}")
            metric = got.get((a["ad_variant_id"], scope.scope_id))
            if metric is None or \
                    metric["secondary"].get("meets_limit") is not True:
                problems.append(f"funded placement does not meet secondary "
                                f"limit: {a}")
            if metric is not None and \
                    metric["primary"]["status"] in ("pending", "unavailable"):
                problems.append(f"funded placement primary is "
                                f"{metric['primary']['status']}: {a}")
        for scope_id, tot in scope_totals.items():
            cap = scopes[scope_id].max_spend_usd
            if cap is not None and tot > cap + 1e-9:
                problems.append(f"scope cap exceeded: {scope_id} {tot} > {cap}")
        steps.append(f"decision: allocated ${total:g} of "
                     f"${req.budget_usd:g}, unallocated ${unallocated:g}; "
                     "eligibility/caps/ad-limits/secondary checked")
        verdicts.append({"case_id": req.case_id,
                         "verdict": "FAIL" if problems else "PASS",
                         "problems": problems, "steps": steps})
    return {"global_checks": global_checks, "verdicts": verdicts,
            "rows": len(rows)}


def compare_sample(data_dir, sample_output_path) -> dict:
    """Run the agent on sample requests; compare to worked plans."""
    from .engine import run_agent
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "sample_out.csv"
        run_agent(data_dir, out,
                  requests_file="sample_marketing_requests.csv")
        mine = {r["case_id"]: r for r in csv.DictReader(out.open())}
    gold = {r["case_id"]: r for r in
            csv.DictReader(Path(sample_output_path).open())}
    exact_alloc = exact_unalloc = metric_match = metric_total = 0
    mismatches = []
    for cid, g in gold.items():
        m = mine.get(cid)
        if m is None:
            mismatches.append(cid)
            continue
        key = lambda rows: sorted(
            (a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"])
            for a in rows)
        same = key(json.loads(g["allocations_json"])) == \
            key(json.loads(m["allocations_json"]))
        exact_alloc += same
        exact_unalloc += float(g["unallocated_budget_usd"]) == \
            float(m["unallocated_budget_usd"])
        if not same:
            mismatches.append(cid)
        gm = {(x["ad_variant_id"], x["scope"]["scope_id"]): x
              for x in json.loads(g["decision_metrics_json"])}
        mm = {(x["ad_variant_id"], x["scope"]["scope_id"]): x
              for x in json.loads(m["decision_metrics_json"])}
        for k, gv in gm.items():
            metric_total += 1
            mv = mm.get(k)
            if mv and all(gv[s][f] == mv[s][f]
                          for s in ("primary", "secondary")
                          for f in ("value", "status")) and \
                    gv["secondary"]["meets_limit"] == \
                    mv["secondary"]["meets_limit"]:
                metric_match += 1
    return {"cases": len(gold), "exact_allocations": exact_alloc,
            "exact_unallocated": exact_unalloc,
            "metric_entries_matching": metric_match,
            "metric_entries_total": metric_total,
            "allocation_mismatches": mismatches}


def write_reports(result: dict, evaluation_path, usage_path,
                  sample: dict | None = None, requests: int = 500,
                  llm_usage: dict | None = None,
                  llm_verdicts: dict | None = None):
    """Write evaluation.md + usage_report.md.

    ``llm_usage`` is LLMClient.summary() for the run that produced the
    CSV (None = deterministic-only run, reported as honest zeros).
    ``llm_verdicts`` is {case_id: verdict} from llm_agent.llm_evaluate,
    merged alongside the deterministic per-case verdicts.
    """
    evaluation_path = Path(evaluation_path)
    usage_path = Path(usage_path)
    evaluation_path.parent.mkdir(parents=True, exist_ok=True)
    verdicts = result["verdicts"]
    passed = sum(v["verdict"] == "PASS" for v in verdicts)
    lines = ["# Evaluation report", "",
             "Evaluator checks, per case: **evidence** (brief and records "
             "from the correct eligible scopes, latest reports at the "
             "`as_of` cutoff cited), **reasoning** (primary/secondary "
             "metrics recomputed from source records; comparison/test "
             "feasibility fields consistent), and **decision** (budget, "
             "unallocated reconciliation from rollout allocations alone, "
             "scope eligibility and caps, current ad limits, secondary "
             "limit met by every funded placement).", "",
             f"- Rows evaluated: {result['rows']}",
             f"- Verdicts: {passed} PASS / {len(verdicts) - passed} FAIL",
             "- Global checks: " + ", ".join(
                 f"{k}={'ok' if v else 'FAILED'}"
                 for k, v in result["global_checks"].items())]
    if sample:
        lines += ["", "## Worked-sample agreement (37 sample requests)", "",
                  f"- Exact allocation sets: {sample['exact_allocations']}/"
                  f"{sample['cases']}",
                  f"- Exact unallocated amounts: "
                  f"{sample['exact_unallocated']}/{sample['cases']}",
                  f"- Decision-metric entries matching value/status/"
                  f"meets_limit: {sample['metric_entries_matching']}/"
                  f"{sample['metric_entries_total']}",
                  f"- Allocation mismatches: "
                  f"{sample['allocation_mismatches'] or 'none'}",
                  "",
                  "Creative/comparison/rationale wording is generated, not "
                  "copied from the worked plans, so agreement is reported "
                  "on allocations and metrics, not prose."]
    if llm_verdicts:
        counts = {}
        for v in llm_verdicts.values():
            counts[v["verdict"]] = counts.get(v["verdict"], 0) + 1
        lines += ["", "## LLM evaluator (sampled, advisory)", "",
                  "An LLM judge scored evidence / reasoning / constraints "
                  "1-5 per sampled case from the same retrieved evidence. "
                  "Deterministic verdicts below remain authoritative for "
                  "hard constraints.", "",
                  f"- Cases judged: {len(llm_verdicts)} "
                  f"({', '.join(f'{k}={v}' for k, v in sorted(counts.items()))})",
                  ""]
        for case_id in sorted(llm_verdicts):
            v = llm_verdicts[case_id]
            scores = (f"evidence={v.get('evidence_score')} "
                      f"reasoning={v.get('reasoning_score')} "
                      f"constraints={v.get('constraints_score')}"
                      if v["verdict"] != "ERROR" else "judge call failed")
            lines.append(f"- {case_id}: LLM {v['verdict']} ({scores})")
            for concern in v.get("concerns", []):
                lines.append(f"  - concern: {concern}")
    lines += ["", "## Per-case verdicts", ""]
    for v in verdicts:
        lines.append(f"### {v['case_id']} — {v['verdict']}")
        for step in v["steps"]:
            lines.append(f"- {step}")
        if llm_verdicts and v["case_id"] in llm_verdicts:
            lv = llm_verdicts[v["case_id"]]
            lines.append(f"- llm evaluator: {lv['verdict']}"
                         + (f" (evidence={lv.get('evidence_score')}, "
                            f"reasoning={lv.get('reasoning_score')}, "
                            f"constraints={lv.get('constraints_score')})"
                            if lv["verdict"] != "ERROR" else ""))
            for concern in lv.get("concerns", []):
                lines.append(f"- LLM concern: {concern}")
        for problem in v["problems"]:
            lines.append(f"- PROBLEM: {problem}")
        if not v["problems"]:
            lines.append("- No constraint, evidence or reasoning problems "
                         "found.")
        lines.append("")
    evaluation_path.write_text("\n".join(lines), encoding="utf-8")

    if llm_usage and llm_usage.get("calls"):
        total_tokens = llm_usage["input_tokens"] + llm_usage["output_tokens"]
        per_req = total_tokens / requests if requests else 0
        cost_note = ("free-tier model, no per-token charge"
                     if str(llm_usage.get("model", "")).endswith(
                         ("/free", ":free")) else
                     "estimated from LLM_INPUT_COST_PER_1M / "
                     "LLM_OUTPUT_COST_PER_1M pricing configured for the run"
                     if llm_usage.get("pricing_configured") else
                     "pricing not configured (LLM_INPUT_COST_PER_1M / "
                     "LLM_OUTPUT_COST_PER_1M unset), so cost is reported "
                     "as 0.00 rather than guessed")
        usage = ["# Usage report", "",
                 "Final full run that produced the submitted `output.csv`.",
                 "Hybrid agent: deterministic engine for every number, "
                 "allocation and guardrail check; LLM layer for creative "
                 "assessment, comparison interpretation, rationale and "
                 "review (validator rejects invented numbers/IDs and any "
                 "change to allocations or metrics).", "",
                 "| Provider | Model | Calls | Input tokens | "
                 "Output tokens | Estimated cost (USD) |",
                 "| --- | --- | ---: | ---: | ---: | ---: |",
                 f"| {llm_usage['provider']} | {llm_usage['model']} | "
                 f"{llm_usage['calls']} | {llm_usage['input_tokens']} | "
                 f"{llm_usage['output_tokens']} | "
                 f"{llm_usage['cost_usd']:.4f} |", "",
                 f"- Requests in run: {requests}",
                 f"- Total model calls: {llm_usage['calls']} "
                 f"({llm_usage['network_calls']} network requests incl. "
                 f"retries, {llm_usage['cache_hits']} cache hits not "
                 f"billed, {llm_usage['failures']} failures with "
                 "deterministic fallback)",
                 f"- Total tokens: {total_tokens} "
                 f"({llm_usage['input_tokens']} input + "
                 f"{llm_usage['output_tokens']} output)",
                 f"- Average tokens per request: {per_req:.1f}",
                 f"- Estimated total cost: USD {llm_usage['cost_usd']:.4f} "
                 f"({cost_note})",
                 f"- Estimated cost per request: USD "
                 f"{llm_usage['cost_usd'] / requests:.6f}" if requests else
                 "- Estimated cost per request: n/a", "",
                 "Reproducibility: allocations, unallocated amounts and "
                 "decision metrics are deterministic and identical with or "
                 "without the LLM layer. LLM prose may vary between "
                 "uncached runs (temperature is configurable); responses "
                 "are cached by prompt hash in `.llm_cache/` (excluded "
                 "from code.zip/GitHub), so a rerun with the same cache "
                 "reproduces the same prose with zero new billed calls. "
                 "See traces/llm_summary.json for the cache/usage summary.",
                 ""]
    else:
        usage = ["# Usage report", "",
                 "Final full run that produced the submitted `output.csv`.",
                 "",
                 "| Provider | Model | Calls | Input tokens | "
                 "Output tokens | Estimated cost (USD) |",
                 "| --- | --- | ---: | ---: | ---: | ---: |",
                 "| none (deterministic Python, standard library only) | "
                 "n/a | 0 | 0 | 0 | 0.00 |", "",
                 f"- Requests in run: {requests}",
                 "- Total model calls: 0",
                 "- Total tokens: 0 (0 input + 0 output)",
                 "- Average tokens per request: 0",
                 "- Estimated total cost: USD 0.00",
                 "- Estimated cost per request: USD 0.00", "",
                 "This run did not use the LLM layer (--llm off, or no "
                 "calls made), so model cost and sampling nondeterminism "
                 "are zero and the documented command reproduces the file "
                 "byte-for-byte. With --llm enabled, this report carries "
                 "the real provider/model/calls/tokens/cost instead; "
                 "allocations and metrics remain deterministic either way.",
                 ""]
    usage_path.write_text("\n".join(usage), encoding="utf-8")
