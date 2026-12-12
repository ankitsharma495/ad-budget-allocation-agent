# Usage report

Final full run that produced the submitted `output.csv`.
Hybrid agent: deterministic engine for every number, allocation and guardrail check; LLM layer for creative assessment, comparison interpretation, rationale and review (validator rejects invented numbers/IDs and any change to allocations or metrics).

| Provider | Model | Calls | Input tokens | Output tokens | Estimated cost (USD) |
| --- | --- | ---: | ---: | ---: | ---: |
| openrouter | meta/muse-ember-1.1:free | 3 | 148113 | 11946 | 0.0000 |

- Requests in run: 500
- Total model calls: 3 (3 network requests incl. retries, 483 cache hits not billed, 0 failures with deterministic fallback)
- Total tokens: 160059 (148113 input + 11946 output)
- Average tokens per request: 320.1
- Estimated total cost: USD 0.0000 (free-tier model, no per-token charge)
- Estimated cost per request: USD 0.000000

Reproducibility: allocations, unallocated amounts and decision metrics are deterministic and identical with or without the LLM layer. LLM prose may vary between uncached runs (temperature is configurable); responses are cached by prompt hash in `.llm_cache/` (excluded from code.zip/GitHub), so a rerun with the same cache reproduces the same prose with zero new billed calls. See traces/llm_summary.json for the cache/usage summary.

Run history note: the submitted prose was produced across a cached
multi-run session on 2026-12-12 (OpenRouter free tier, 41 of 50 daily
free requests used in total including smoke tests and retries). The
main enrichment run made 24 calls (1,291,030 input + 199,675 output
tokens); a final correction run (below) made 3 calls with 483 cache
hits. Total cost remained USD 0.00 on the free model.
