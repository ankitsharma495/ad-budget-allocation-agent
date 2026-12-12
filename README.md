# Ad Budget Allocation Agent

Deterministic, evidence-gated agent for the HackerRank Orchestrate
December 2026 challenge ("Are the Campaigns Working?"). It recommends which
ads to fund, where, and how much — within each client's budget and secondary
limit — and leaves unsupported spend unallocated with a reason.

**No LLM is used in any number or allocation.** The core is Python 3.10+
standard library only: zero model calls, zero API keys, zero cost, and
byte-for-byte reproducible output. An optional narrator prompt lives in
`prompts/narrator.md` and is disabled by default.

## Reproduce `output.csv` (one command)

Place the supplied dataset at `dataset-repo/dataset/` (or pass `--data`),
then:

```bash
python3 run.py --data dataset-repo/dataset --output output.csv \
    --trace traces/scored_trace.jsonl --evaluate
```

This writes the 500-row `output.csv`, the scored agent traces
(`traces/scored_trace.jsonl`), and both evaluator reports
(`evaluation/evaluation.md`, `evaluation/usage_report.md`).

Expected dataset layout:

```text
dataset/
  marketing_requests.csv          # 500 scored requests
  sample_marketing_requests.csv   # 37 sample requests (validation)
  sample_output.csv               # 37 worked plans (validation)
  campaign_briefs/                # 30 campaign briefs (.md)
  media/                          # creative assets
  case_scopes.sqlite  ads.sqlite  delivery_report.sqlite
  outcome_reports.sqlite  secondary_reports.sqlite
  ad_limits.sqlite  ab_tests.sqlite  video_segment_metrics.sqlite
```

Demo without the dataset (synthetic trap fixtures, clearly not scored):

```bash
python3 run.py --demo     # -> demo/demo-output.csv (12 fixture cases)
python3 -m unittest discover -s tests -v
```

## Architecture

```text
run.py                          CLI: agent + evaluator + demo
src/ad_budget_agent/
  adapters.py   Schema-flexible loaders. Introspects SQLite tables/columns,
                alias-maps column names, parses briefs/requests. Missing
                optional sources are reported unavailable, never invented.
                Join chain: case_id -> case_scopes, scope_id ->
                delivery_report, delivery_id -> outcome/secondary reports,
                ad_id -> ads.
  tools.py      The four typed tools (below) with a call trace.
  engine.py     Deterministic decision engine, question-rule parsing,
                hard post-check, exact CSV output contract.
  evaluator.py  Independent evidence/reasoning/decision checks that read
                output.csv back from disk; worked-sample comparison;
                evaluation.md + usage_report.md writers.
  fixtures.py   Synthetic dataset in the real schema exercising the traps.
tests/test_agent.py   16 stdlib unittests (traps + contract + samples).
prompts/narrator.md   Optional, disabled LLM narrator prompt.
```

### Tools

1. `get_client_brief(client_id)` — goal, audience, qualifying outcome,
   budget, testing allowance, deadline; `status: unavailable` if absent.
2. `query_performance(filters)` — per eligible scope/ad: impressions,
   clicks, spend, qualifying outcomes, secondary numerator/denominator,
   sample size, freshness, report IDs. Evidence rule (validated against
   all 37 worked samples): for each delivery take the **latest** outcome /
   secondary report with `reported_on <= as_of` for the request's own
   success event / secondary metric. Later signed/reconciled reports
   replace earlier snapshots; reports after `as_of` are future evidence
   and ignored. A null count on the latest visible report is `pending`
   (not zero); no visible report or a zero denominator is `unavailable`.
3. `inspect_creative(ad_id, version_id)` — copy, CTA, media path, brand,
   source (campaign/peer), video segment metrics with timestamps.
   Instruction-like text in copy is flagged and treated as data only.
4. `compare(a, b, metric)` — difference, ratio, approximate standard
   error for rates, and a sample-size confidence level with warnings.

### Decision rules

Guardrail first, then rank by the client's objective — never clicks:

- Fund only eligible scopes, campaign ads (peer ads are idea/benchmark
  only), confirmed qualifying outcomes (> 0), and placements whose
  secondary metric **meets** its limit. Pending/unavailable secondary or
  primary evidence cannot fund.
- Rank by objective: lowest `cost_per_outcome`; highest net value per
  observed spend dollar (`net_value` = outcomes × (contribution −
  incentive) − spend, contribution from `outcome_value_usd`, signed terms
  in the request, or signed finance terms in the current ad-limit record);
  most outcomes per spend dollar (`max_confirmed_outcomes`), or projected
  whole outcomes rounded down for signed one-block bookings.
- Allocate greedily in rank order up to the tightest of scope cap,
  current ad limit (latest `effective_on`/`reported_on` at or before
  `as_of`; future limits ignored), shared cap, and remaining budget.
  A second placement fills a scope when the winner is ad-limit-capped.
- Question-specific rules override defaults: minimum confirmed outcomes,
  shared caps (latest effective at cutoff), signed contribution per ad,
  one-block/no-partial bookings, projection rounding down,
  full-budget alternatives (fund at most one, only if net-positive),
  conditional follow-up tests (only on a settled zero), test pricing.
- `unallocated_budget_usd` is computed from rollout allocations alone;
  proposed test costs are reported inside `comparisons_json`
  (`estimated_cost_usd` = both arms + fees, `available_for_test_usd`,
  `fits_budget`, and `fits_deadline` only when the request states a
  result date), never subtracted from unallocated.
- A deterministic post-check (`validate_plan`) re-verifies budget,
  reconciliation, eligibility, scope caps, ad limits and the secondary
  limit for every funded placement and fails the run on any violation.

### How comparisons are used

Completed A/B tests whose arms ran in the case's scopes and were reported
by `as_of` are analyzed when the request asks about a comparison/edit:
arms, what varied, what was held fixed, and a finding with each arm's
primary/secondary result and limit pass/fail. A single element is credited
only when the design isolates it; multi-element differences compare the
full ads. Language comparisons check copy against the audience language
setting. Proposed tests name the single varied element, held-fixed list,
and the decision rule that would switch the plan, with cost/feasibility
fields when the request gives prices. Creative recommendations cite the
exact copy line, media path, or video timestamp (segment with the most
CTA clicks) behind the idea; peer creatives inspire tests but are not
used as benchmarks unless goal, audience and window are comparable.

### How the evaluator reviews decisions

`evaluator.py` reads the generated CSV back from disk and, per case,
checks **evidence** (brief and eligible-scope records cited, cutoff
respected), **reasoning** (every decision metric recomputed from the
latest-at-cutoff source reports; comparison feasibility fields
consistent), and **decision** (budget, unallocated reconciliation,
eligibility, scope caps, current ad limits, secondary limit met by every
funded placement, no funding on pending/unavailable primary evidence).
It emits one verdict per scored `case_id` in `evaluation/evaluation.md`
and the token/cost report in `evaluation/usage_report.md` (0 model
calls, 0 tokens, USD 0.00 — stated honestly; the deterministic core has
no sampling nondeterminism).

Validation on the 37 worked samples: **37/37 exact allocation sets,
37/37 exact unallocated amounts, 270/270 decision-metric entries**
matching value/status/`meets_limit`. Creative/comparison/rationale prose
is generated, not copied, so agreement is claimed on allocations and
metrics, not wording.

## Assumptions and resolved open questions

- One goal metric and one guardrail per request (from the request row);
  budget fixed in USD; each case independent (no cross-client moves).
- Budget may move between eligible markets/scopes in the same case;
  there is no minimum spend per funded ad beyond caps/clearances.
- "Enough evidence" = confirmed outcomes > 0, secondary limit
  established as met, plus any request-stated minimum. Small samples are
  flagged via `compare()` confidence rather than silently scaled.
- Testing allowance comes from the brief; test spend is assessed against
  the balance after rollout and never deducted from unallocated.
- Output format is exactly the 8-column contract: UTF-8, LF, compact
  single-line JSON cells, `[]` empty, `null` pending/undefined, `0`
  measured zero. Metric statuses: confirmed / pending / unavailable /
  partial_window / projected.

## Submission files

- `output.csv` — generated by the command above (500 rows). Never
  hand-edit; fix the code and rerun.
- `code.zip` — this tree (agent, evaluator, tools, prompts, tests,
  README, dependency manifest, scored traces, both evaluation reports),
  excluding the supplied dataset, media, caches and any credentials.
  Inside the ZIP, reports sit at `evaluation/evaluation.md` and
  `evaluation/usage_report.md`.
- `chat_transcript.zip` — `log.txt` + `agent-trace.zip` at the archive
  root, prepared separately per the challenge instructions.

`.gitignore` excludes `dataset-repo/`, all dataset files/media/SQLite,
generated artifacts, caches and secrets, so the tree is push-ready
without redistributing the challenge dataset. No credentials exist
anywhere in this project.
