# Usage report

Final full run that produced the submitted `output.csv`.
Hybrid agent: deterministic engine for every number, allocation and guardrail check; LLM layer for creative assessment, comparison interpretation, rationale and review (validator rejects invented numbers/IDs and any change to allocations or metrics).

| Provider | Model | Calls | Input tokens | Output tokens | Estimated cost (USD) |
| --- | --- | ---: | ---: | ---: | ---: |
| openrouter | meta/muse-ember-1.1:free | 2 | 116384 | 3574 | 0.0000 |

- Requests in run: 500
- Total model calls: 2 (2 network requests incl. retries, 500 cache hits not billed, 0 failures with deterministic fallback)
- Total tokens: 119958 (116384 input + 3574 output)
- Average tokens per request: 239.9
- Estimated total cost: USD 0.0000 (free-tier model, no per-token charge)
- Estimated cost per request: USD 0.000000

Reproducibility: allocations, unallocated amounts and decision metrics are deterministic and identical with or without the LLM layer. LLM prose may vary between uncached runs (temperature is configurable); responses are cached by prompt hash in `.llm_cache/` (excluded from code.zip/GitHub), so a rerun with the same cache reproduces the same prose with zero new billed calls. See traces/llm_summary.json for the cache/usage summary.

VLM run: nvidia/nemotron-3.5-super-vl:free inspected 55/56 funded
media in 6 calls (+8 cache hits from a smoke run), 24,887 input +
27,693 output tokens, USD 0.00 on the free model. See
traces/vlm_summary.json.
