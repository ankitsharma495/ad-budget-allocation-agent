# Usage report

Final full run that produced the submitted `output.csv`.

| Provider | Model | Calls | Input tokens | Output tokens | Estimated cost (USD) |
| --- | --- | ---: | ---: | ---: | ---: |
| none (deterministic Python, standard library only) | n/a | 0 | 0 | 0 | 0.00 |

- Requests in run: 500
- Total model calls: 0
- Total tokens: 0 (0 input + 0 output)
- Average tokens per request: 0
- Estimated total cost: USD 0.00
- Estimated cost per request: USD 0.00

The agent core is deterministic code: tools, ranking, guardrail/budget post-checks and the evaluator make no model calls, so there is no model cost or sampling nondeterminism in `output.csv`. An optional LLM narrator prompt is included in `prompts/narrator.md` but is disabled by default and was not used for this run. Re-running the documented command on the same dataset reproduces the same file byte-for-byte.
