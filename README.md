# Ad Budget Allocation Agent

Hybrid agent for the HackerRank Orchestrate December 2026 challenge
("Are the Campaigns Working?"). It recommends which ads to fund, where, and
how much — within each client's budget and secondary limit — and leaves
unsupported spend unallocated with a reason.

**Architecture in one line:** a deterministic, evidence-gated engine owns
every number, allocation and guardrail check; an LLM reasoning layer
(batched: 20 cases per call by default) owns creative assessment, comparison interpretation,
rationale/triggers and a challenge review of the plan — behind a validator
that rejects invented numbers/IDs and any change to allocations or metrics.
Python 3.10+ standard library only, no keys in code. Without `--llm` the
run is deterministic-only: zero model calls, byte-for-byte reproducible.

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

Hybrid run with the LLM layer (OpenRouter free shown — the chosen final
run; Groq/OpenAI/Anthropic also supported). Allocations, unallocated amounts and decision metrics are
identical to the deterministic run — only creative/comparison/rationale
prose is enriched, and the usage report carries real calls/tokens/cost:

```bash
LLM_PROVIDER=openrouter OPENROUTER_API_KEY=... \
python3 run.py --data dataset-repo/dataset --output output.csv \
    --trace traces/scored_trace.jsonl --evaluate --llm \
    --llm-evaluate sample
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
                evaluation.md + usage_report.md writers (deterministic
                verdicts + optional LLM-judge section + real usage).
  llm.py        Provider-agnostic LLM client: OpenAI-compatible APIs
                (OpenAI/Groq/OpenRouter/custom base_url) and Anthropic
                Messages; structured JSON + schema validation with
                retry-on-invalid; usage/token/cost accounting; prompt-
                hash response cache; timeouts; 429/5xx backoff; explicit
                User-Agent (Groq/Cloudflare rejects urllib's default).
                Transport is injectable for tests and local auth wrappers.
  llm_agent.py  Evidence payload builder, one-call-per-case enrichment
                (creative/comparison/rationale/review), deterministic
                validator post-check, per-case fallback, LLM evaluator.
  fixtures.py   Synthetic dataset in the real schema exercising the traps.
tests/          31 stdlib unittests (traps + contract + samples + mocked
                LLM transport: schema retry, cache, backoff, invented-
                number rejection, fallback, allocations unchanged).
prompts/        system.md, creative.md, comparison.md, rationale.md,
                evaluator.md (+ legacy narrator.md).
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
and the token/cost report in `evaluation/usage_report.md` (real
provider/model/calls/tokens/cost for `--llm` runs; honest zeros for
deterministic-only runs). With `--llm-evaluate`, an LLM judge additionally
scores evidence/reasoning/constraints 1-5 on a sample (default 37 cases)
and its verdicts/concerns are merged into `evaluation.md` alongside the
authoritative deterministic verdicts.

Validation on the 37 worked samples: **37/37 exact allocation sets,
37/37 exact unallocated amounts, 270/270 decision-metric entries**
matching value/status/`meets_limit`. Creative/comparison/rationale prose
is generated, not copied, so agreement is claimed on allocations and
metrics, not wording.

## LLM layer (hybrid design)

```text
dataset --> tools (brief / performance / creative / compare)
        --> deterministic engine: metrics, ranking, allocations,
            guardrail + budget post-check        [owns all numbers]
        --> evidence payload (brief, metrics, creative copy/media +
            video segments, comparisons) as DATA, injection-guarded
        --> LLM, batched 20 cases/call: creative assessment + recs,
            comparison interpretation, rationale + what-would-change
            triggers, challenge/review verdict, cited evidence claims
        --> deterministic validator: allocations / unallocated /
            decision_metrics asserted byte-identical; any invented
            number or ID rejects that section (deterministic text kept);
            evidence claims must cite existing source IDs
        --> output.csv + traces (incl. traces/llm_summary.json)
        --> evaluator: deterministic checks for all cases +
            optional LLM judge on a sample (--llm-evaluate)
```

Why hybrid: the challenge warns against purely deterministic/regex code,
and creative/comparison judgment is exactly where an LLM adds value — but
money movement must never depend on sampling. So the LLM reasons and
explains; code decides and verifies. Per-case LLM failure falls back to
the deterministic plan and is logged in the trace; the run never fails
because the model did.

### Configuration (environment only, never keys in code)

| Env var | Meaning |
| --- | --- |
| `LLM_PROVIDER` | `groq` \| `openai` \| `openrouter` \| `anthropic` \| `custom` |
| `LLM_MODEL` | model name (OpenRouter default `openrouter/free`; pin a `:free` model for reproducibility — the actual model returned per call is recorded in the trace/usage summary either way. Groq default `openai/gpt-oss-120b`) |
| `LLM_API_KEY` | generic key, or `GROQ_API_KEY` / `OPENAI_API_KEY` / `OPENROUTER_API_KEY` / `ANTHROPIC_API_KEY` |
| `LLM_BASE_URL` | override API base (required for `custom`) |
| `LLM_INPUT_COST_PER_1M`, `LLM_OUTPUT_COST_PER_1M` | pricing for the usage report; Groq `openai/gpt-oss-120b` defaults to $0.15 / $0.60 per 1M, other models report cost as not configured unless set |
| `LLM_CACHE_DIR` | response cache (default `.llm_cache/`, gitignored, excluded from code.zip; only `traces/llm_summary.json` ships) |
| `LLM_TIMEOUT_S`, `LLM_MAX_TOKENS`, `LLM_TEMPERATURE`, `LLM_JSON_MODE` | call tuning |
| `LLM_VLM_MODEL` | vision model for `--vlm` (default `nvidia/nemotron-3.5-super-vl:free`) |

```bash
# OpenRouter free (chosen for the final run; 20 req/min, 50 req/day
# without credits -- pacing + batching + per-case cache are built for it)
LLM_PROVIDER=openrouter OPENROUTER_API_KEY=... \
python3 run.py --data dataset-repo/dataset --output output.csv \
    --trace traces/scored_trace.jsonl --evaluate --llm --llm-evaluate sample

# Groq / OpenAI / Anthropic: swap provider + key env var
LLM_PROVIDER=groq      GROQ_API_KEY=...      python3 run.py ... --llm
LLM_PROVIDER=openai    OPENAI_API_KEY=...    python3 run.py ... --llm
LLM_PROVIDER=anthropic ANTHROPIC_API_KEY=... python3 run.py ... --llm
```

Structured output: enrichment must return `{creative_assessment,
creative_recommendations[{ad_variant_id, element, proposed_change,
reference, reason, source_id}], comparison_interpretation, rationale,
what_would_change[], review{verdict, confidence, concerns[]},
evidence_claims[{source_id, detail}]}`; the LLM evaluator returns
`{verdict: PASS|CONCERN|FAIL, evidence_score, reasoning_score,
constraints_score, concerns[]}`. Both are schema-validated in code
(`llm_agent.ENRICHMENT_SCHEMA` / `EVALUATOR_SCHEMA`) with retry-on-invalid.

Call budget (free-tier aware): enrichment is **batched, 20 cases per
chat completion by default** (`--llm-batch-size`), returning a structured
JSON array keyed by `case_id` with per-case validation/fallback; the LLM
evaluator batches the same way. Final run: 500/20 = **25 enrichment calls
+ 37/20 = 2 evaluator calls = 27 calls total**, inside OpenRouter free's
50/day, paced to 20/min (`LLM_REQUESTS_PER_MINUTE`, default 20 for
OpenRouter) with `Retry-After` respected on 429s. Per-case results are
cached (`.llm_cache/cases/`), so an interrupted run resumes by sending
only unfinished cases — no quota is re-spent. Measured evidence payloads
are ~5.5-11.8k chars/case (median ~9.2k) plus ~3.5k chars of system
prompt, roughly 3.2k input tokens/case; a 20-case batch is therefore
~65k input tokens, so pick a free model whose context fits that (or lower
`--llm-batch-size`, trading calls for context). `openrouter/free` routes
to a concrete free model per call; the actual model returned is recorded
in `traces/llm_summary.json` and the usage report, and `LLM_MODEL` can pin
a specific `:free` model instead. `--llm-max-cases N` caps enrichment for
smoke tests; `--llm-batch-size 1` restores one call per case on paid
providers.

## VLM media-inspection layer (`--vlm`)

The text layers only see ad copy, media paths and segment metrics; the
VLM layer opens the actual local media files of every funded ad
(`src/ad_budget_agent/vlm.py`, prompt in `prompts/vlm.md`):

- **Still extraction:** JPEG/PNG/WebP resized to <=768px (Pillow if
  available, raw bytes otherwise); MP4/MOV/WebM sampled with `ffmpeg`
  at ~1s, plus ~5s when the clip is longer than 8s. Missing files or a
  missing `ffmpeg` degrade to a per-media fallback, never a crash.
- **Batched inspection:** 8 media per chat completion
  (`--vlm-batch-size`) with interleaved text labels (media_path,
  ad_id, copy as DATA) and `image_url` data-URL parts. The 56 funded
  unique media therefore cost **7 calls**. Model: `LLM_VLM_MODEL`,
  default `nvidia/nemotron-3.5-super-vl:free` (multimodal,
  OpenAI-compatible); OpenRouter reasoning is kept minimal/excluded.
  Structured JSON `{results: [{media_path, visible_product,
  on_screen_text, dominant_visual, brand_visible,
  instruction_like_text, keep_visible}]}` is schema-validated with
  retry-on-invalid, exactly like the text layer.
- **Injection guard:** on-screen text is DATA. The prompt requires
  instruction-like text in a creative to be flagged
  (`instruction_like_text`), never obeyed.
- **Merge:** each funded ad with a successful inspection gains a
  creative-recommendation entry (`element: "visual (VLM-inspected)"`,
  "Keep visible: ...", reference = media_path, full `vlm_finding`
  attached). Allocations, unallocated budget and decision metrics are
  asserted byte-identical before/after the merge.
- **Cache/cost:** per-media results cached in `.llm_cache/vlm/`
  keyed by file-content hash + model (excluded from code.zip/GitHub),
  so reruns spend no quota. `traces/vlm_summary.json` records media
  inspected, calls, tokens, failures and the actual model returned.
  On the free model the marginal cost is USD 0.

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
- `code.zip` — this tree (agent incl. LLM layer, evaluator, tools,
  prompts, tests, README, dependency manifest, scored traces incl.
  `traces/llm_summary.json`, both evaluation reports), excluding the
  supplied dataset, media, `.llm_cache/` and any credentials.
  Inside the ZIP, reports sit at `evaluation/evaluation.md` and
  `evaluation/usage_report.md`.
- `chat_transcript.zip` — `log.txt` + `agent-trace.zip` at the archive
  root, prepared separately per the challenge instructions.

`.gitignore` excludes `dataset-repo/`, all dataset files/media/SQLite,
generated artifacts, caches and secrets, so the tree is push-ready
without redistributing the challenge dataset. No credentials exist
anywhere in this project.
