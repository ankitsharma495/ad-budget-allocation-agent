#!/usr/bin/env python3
"""One-command reproduction.

Real scored run:
  python3 run.py --data dataset-repo/dataset --output output.csv \
      --trace traces/scored_trace.jsonl --evaluate

Demo (synthetic fixtures, no dataset needed):
  python3 run.py --demo
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from ad_budget_agent.engine import run_agent          # noqa: E402
from ad_budget_agent.evaluator import (compare_sample,  # noqa: E402
                                       evaluate, write_reports)
from ad_budget_agent.fixtures import generate_fixtures  # noqa: E402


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
    args = ap.parse_args()

    if args.demo:
        generate_fixtures("demo_data")
        plans = run_agent("demo_data", "demo/demo-output.csv",
                          trace_path="traces/demo_trace.jsonl")
        result = evaluate("demo_data", "demo/demo-output.csv")
        write_reports(result, "demo/evaluation.md", "demo/usage_report.md",
                      requests=len(plans))
        passed = sum(v["verdict"] == "PASS" for v in result["verdicts"])
        print(f"demo: {len(plans)} rows -> demo/demo-output.csv "
              f"(evaluator {passed}/{len(plans)} PASS)")
        return

    plans = run_agent(args.data, args.output, requests_file=args.requests,
                      trace_path=args.trace)
    print(f"{len(plans)} rows -> {args.output}")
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
                      requests=len(plans))
        passed = sum(v["verdict"] == "PASS" for v in result["verdicts"])
        print(f"evaluator: {passed}/{len(result['verdicts'])} PASS -> "
              "evaluation/evaluation.md, evaluation/usage_report.md")


if __name__ == "__main__":
    main()
