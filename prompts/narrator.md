# Legacy narrator prompt (superseded)

The shipped hybrid agent uses the structured prompts in this directory:
`system.md`, `creative.md`, `comparison.md`, `rationale.md` for the
one-call-per-case enrichment, and `evaluator.md` for the LLM judge.
See README "LLM layer" for schemas, configuration and the deterministic
validator that bounds what the model may change. This file is kept only
as history of the earlier deterministic-only design.
