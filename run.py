#!/usr/bin/env python3
"""One-command reproduction (deterministic core + optional LLM layer).

Deterministic scored run (byte-for-byte reproducible, 0 model calls):
  python3 run.py --data dataset-repo/dataset --output output.csv \
      --trace traces/scored_trace.jsonl --evaluate

Hybrid run (LLM creative/comparison/rationale/review, deterministic
guardrail; allocations + metrics identical to the deterministic run):
  LLM_PROVIDER=openrouter OPENROUTER_API_KEY=... \
  python3 run.py --data dataset-repo/dataset \
      --output output.csv --trace traces/scored_trace.jsonl \
      --evaluate --llm --llm-evaluate sample

Demo (synthetic fixtures, no dataset needed):
  python3 run.py --demo
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from ad_budget_agent.engine import run_agent          # noqa: E402
from ad_budget_agent.evaluator import (compare_sample,  # noqa: E402
                                       evaluate, write_reports)
from ad_budget_agent.fixtures import generate_fixtures  # noqa: E402
from ad_budget_agent.llm import LLMClient, LLMConfig, LLMConfigError  # noqa: E402


def _llm_client(args):
    """Build the LLM client from env, or exit clearly before any output."""
    if not (args.llm or args.llm_evaluate or args.vlm):
        return None
    try:
        config = LLMConfig.from_env()
    except LLMConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)
    if args.llm_cache_dir:
        config.cache_dir = args.llm_cache_dir
    return LLMClient(config)


def _write_llm_summary(client, plans, path="traces/llm_summary.json"):
    """Cache/usage summary shipped with traces (cache itself is excluded)."""
    if client is None:
        return
    statuses = {}
    for plan in plans:
        status = (plan.get("llm") or {}).get("status", "not_run")
        statuses[status] = statuses.get(status, 0) + 1
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(
        {**client.summary(), "cases": len(plans),
         "enrichment_statuses": statuses,
         "cache_dir_excluded_from_submission": True},
        indent=2), encoding="utf-8")
    s = client.summary()
    print(f"llm: {s['provider']}/{s['model']} calls={s['calls']} "
          f"cache_hits={s['cache_hits']} failures={s['failures']} "
          f"tokens={s['input_tokens']}+{s['output_tokens']} "
          f"cost=${s['cost_usd']:.4f} -> {path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="dataset-repo/dataset",
                    help="dataset directory (marketing_requests.csv, "
                         "campaign_briefs/, *.sqlite, media/)")
    ap.add_argument("--output", default="output.csv")
    ap.add_argument("--requests", default="marketing_requests.csv")
    ap.add_argument("--trace", default="traces/scored_trace.jsonl")
    ap.add_argument("--evaluate", action="store_true",
                    help="also write evaluation/evaluation.md and "
                         "evaluation/usage_report.md")
    ap.add_argument("--demo", action="store_true",
                    help="generate synthetic fixtures and run on them")
    ap.add_argument("--llm", action="store_true",
                    help="enrich creative/comparison/rationale/review with "
                         "batched LLM calls (env: LLM_PROVIDER, "
                         "LLM_MODEL, LLM_API_KEY or provider key). "
                         "Allocations/metrics stay deterministic.")
    ap.add_argument("--llm-evaluate", nargs="?", const="sample",
                    default=None, metavar="sample|all|N",
                    help="LLM-judge sampled cases (default sample = up to "
                         "37 evenly spaced; 'all' or an integer count). "
                         "Implies an LLM client; merged into evaluation.md")
    ap.add_argument("--llm-batch-size", type=int, default=20,
                    help="cases per LLM chat completion (default 20: "
                         "500 cases = 25 enrichment calls, inside "
                         "OpenRouter free 20/min + 50/day; 1 = per-case)")
    ap.add_argument("--llm-max-cases", type=int, default=None,
                    help="enrich at most N cases (smoke test / cost cap)")
    ap.add_argument("--vlm", action="store_true",
                    help="inspect funded creatives' actual media files "
                         "with a vision model (env LLM_VLM_MODEL, "
                         "default nvidia/nemotron-3.5-super-vl:free) "
                         "and merge visual findings into creative "
                         "recommendations. Implies an LLM client; "
                         "allocations/metrics stay deterministic.")
    ap.add_argument("--vlm-batch-size", type=int, default=8,
                    help="media files per VLM call (default 8: 56 "
                         "funded unique media = 7 calls)")
    ap.add_argument("--llm-cache-dir", default=None,
                    help="response cache dir (default .llm_cache, "
                         "excluded from code.zip/GitHub)")
    args = ap.parse_args()

    client = _llm_client(args)   # validates key before writing anything

    if args.demo:
        generate_fixtures("demo_data")
        plans = run_agent("demo_data", "demo/demo-output.csv",
                          trace_path="traces/demo_trace.jsonl",
                          llm_client=client if args.llm else None,
                          llm_max_cases=args.llm_max_cases,
                          llm_batch_size=args.llm_batch_size,
                          vlm_client=client if args.vlm else None,
                          vlm_batch_size=args.vlm_batch_size)
        llm_verdicts = _maybe_llm_evaluate(args, client, "demo_data", plans)
        result = evaluate("demo_data", "demo/demo-output.csv")
        write_reports(result, "demo/evaluation.md", "demo/usage_report.md",
                      requests=len(plans),
                      llm_usage=client.summary() if client else None,
                      llm_verdicts=llm_verdicts)
        _write_llm_summary(client, plans)
        passed = sum(v["verdict"] == "PASS" for v in result["verdicts"])
        print(f"demo: {len(plans)} rows -> demo/demo-output.csv "
              f"(evaluator {passed}/{len(plans)} PASS)")
        return

    plans = run_agent(args.data, args.output, requests_file=args.requests,
                      trace_path=args.trace,
                      llm_client=client if args.llm else None,
                      llm_max_cases=args.llm_max_cases,
                      llm_batch_size=args.llm_batch_size,
                      vlm_client=client if args.vlm else None,
                      vlm_batch_size=args.vlm_batch_size)
    print(f"{len(plans)} rows -> {args.output}")
    llm_verdicts = _maybe_llm_evaluate(args, client, args.data, plans)
    _write_llm_summary(client, plans)
    if args.evaluate:
        result = evaluate(args.data, args.output)
        sample = None
        sample_path = Path(args.data) / "sample_output.csv"
        if sample_path.exists():
            sample = compare_sample(args.data, sample_path)
            print(f"sample agreement: allocations "
                  f"{sample['exact_allocations']}/{sample['cases']}, "
                  f"metrics {sample['metric_entries_matching']}/"
                  f"{sample['metric_entries_total']}")
        write_reports(result, "evaluation/evaluation.md",
                      "evaluation/usage_report.md", sample=sample,
                      requests=len(plans),
                      llm_usage=client.summary() if client else None,
                      llm_verdicts=llm_verdicts)
        passed = sum(v["verdict"] == "PASS" for v in result["verdicts"])
        print(f"evaluator: {passed}/{len(result['verdicts'])} PASS -> "
              "evaluation/evaluation.md, evaluation/usage_report.md")


def _maybe_llm_evaluate(args, client, data_dir, plans):
    if not args.llm_evaluate or client is None:
        return None
    from ad_budget_agent.adapters import DataStore
    from ad_budget_agent.llm_agent import llm_evaluate
    sample = args.llm_evaluate
    if sample not in ("sample", "all"):
        try:
            sample = int(sample)
        except ValueError:
            print(f"error: --llm-evaluate expects sample|all|N, "
                  f"got {sample!r}", file=sys.stderr)
            raise SystemExit(2)
    verdicts = llm_evaluate(DataStore(data_dir), plans, client,
                            sample=sample,
                            batch_size=args.llm_batch_size)
    counts = {}
    for v in verdicts.values():
        counts[v["verdict"]] = counts.get(v["verdict"], 0) + 1
    print(f"llm evaluator: {len(verdicts)} cases judged {counts}")
    return verdicts


if __name__ == "__main__":
    main()
