# Evaluation report

Evaluator checks, per case: **evidence** (brief and records from the correct eligible scopes, latest reports at the `as_of` cutoff cited), **reasoning** (primary/secondary metrics recomputed from source records; comparison/test feasibility fields consistent), and **decision** (budget, unallocated reconciliation from rollout allocations alone, scope eligibility and caps, current ad limits, secondary limit met by every funded placement).

- Rows evaluated: 500
- Verdicts: 500 PASS / 0 FAIL
- Global checks: utf8_lf=ok, header_exact=ok, row_count_matches_requests=ok, case_ids_match=ok

## Worked-sample agreement (37 sample requests)

- Exact allocation sets: 37/37
- Exact unallocated amounts: 37/37
- Decision-metric entries matching value/status/meets_limit: 270/270
- Allocation mismatches: none

Creative/comparison/rationale wording is generated, not copied from the worked plans, so agreement is reported on allocations and metrics, not prose.

## LLM evaluator (sampled, advisory)

An LLM judge scored evidence / reasoning / constraints 1-5 per sampled case from the same retrieved evidence. Deterministic verdicts below remain authoritative for hard constraints.

- Cases judged: 37 (PASS=37)

- case_109: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_124: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_142: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_158: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_176: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_193: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_211: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_226: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_242: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_257: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_275: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_294: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_309: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_325: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_340: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_358: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_36: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_376: LLM PASS (evidence=5 reasoning=4 constraints=5)
  - concern: Creative opening suggestion relies on CTA clicks in video-segment_583, but plan correctly treats it only as a proposed controlled test and does not credit a single element from ab-test_376
- case_390: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_406: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_421: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_436: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_451: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_465: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_481: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_498: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_516: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_533: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_547: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_55: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_567: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_580: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_596: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_609: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_626: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_72: LLM PASS (evidence=5 reasoning=5 constraints=5)
- case_87: LLM PASS (evidence=5 reasoning=5 constraints=5)

## Per-case verdicts

### case_36 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_37 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $100 of $130, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_38 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_41 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-12
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_43 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_44 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_46 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-04-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_47 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_48 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_49 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_50 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-01-27
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $115 of $166, unallocated $51; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_52 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_54 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $160, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_55 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-08-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_57 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-03-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_58 — PASS
- evidence: 17 refs cited; brief cited; cutoff as_of=2026-08-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_59 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_60 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_61 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-09-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_62 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_63 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $131 of $145, unallocated $14; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_64 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_65 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_67 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_68 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-09-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_70 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_71 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_72 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_73 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_74 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_75 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-01-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_76 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_77 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-08-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_78 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-09-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_80 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_81 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-06-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_82 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $125, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_83 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_85 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_86 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_87 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-06-02
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_88 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-01-27
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $149 of $166, unallocated $17; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_89 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_90 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_91 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-04-07
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $147 of $174, unallocated $27; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_93 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_94 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_99 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_100 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-05-05
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_101 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_102 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-06-02
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_103 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_106 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-07-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_107 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_109 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_111 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-11-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_112 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_113 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-04-07
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $109 of $174, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_114 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-07-01
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_115 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_116 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-05-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_117 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-12
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_118 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 0 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_119 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_121 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-09-23
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $122 of $184, unallocated $62; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_122 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-07-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $139 of $176, unallocated $37; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_123 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_124 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_126 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_127 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_128 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_129 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $70 of $140, unallocated $70; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_131 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_132 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_133 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-01-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_134 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-12
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_135 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_138 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-12-09
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $181, unallocated $46; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_139 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $80 of $160, unallocated $80; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_140 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-02-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_141 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_142 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_143 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_145 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-09-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_147 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_148 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_149 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-08-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_150 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_151 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_152 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_153 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-01-13
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $153 of $196, unallocated $43; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_155 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_156 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_157 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_158 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_160 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_161 — PASS
- evidence: 17 refs cited; brief cited; cutoff as_of=2026-09-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_162 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_164 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_165 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_166 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_168 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_169 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-08-22
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_170 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_171 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_172 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_173 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_175 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_176 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-03-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_177 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_178 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-08-22
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_179 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_180 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_182 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-01-13
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $133 of $196, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_183 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_184 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_188 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_189 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_190 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-07-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_191 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $75 of $150, unallocated $75; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_192 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_193 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-07-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_195 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-05-05
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $160, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_196 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_197 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $142 of $155, unallocated $13; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_198 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_199 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_200 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_201 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-25
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $115 of $160, unallocated $45; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_202 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_205 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_207 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $120, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_208 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-03-14
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_209 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_210 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_211 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_212 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-06-18
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $112 of $155, unallocated $43; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_213 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_214 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_215 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_216 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_217 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-08-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_218 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_219 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_221 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $115 of $130, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_222 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_224 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $130, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_225 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $75 of $150, unallocated $75; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_226 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_227 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-06-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_228 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_229 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_231 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_232 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_233 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-03-11
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $171 of $215, unallocated $44; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_234 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-02-07
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_235 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_236 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_237 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-12-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_238 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_240 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_241 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-02-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_242 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_243 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_244 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_245 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_246 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_247 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $107 of $120, unallocated $13; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_249 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_250 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_251 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_253 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_254 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $80 of $160, unallocated $80; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_255 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_256 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-11-18
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_257 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-09-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_258 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $140, unallocated $35; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_260 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-08-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_261 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-01-28
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_263 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_264 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_265 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-05-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $150, unallocated $40; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_266 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-01-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $100 of $130, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_267 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_268 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_270 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-07-25
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_272 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_273 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_274 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-01-31
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_275 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $155, unallocated $25; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_276 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_277 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_281 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_282 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_283 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-03-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_285 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-06-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_287 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_288 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-03-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_289 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-10-09
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_290 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $80 of $160, unallocated $80; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_291 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_293 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-06-02
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_294 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_295 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-30
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_296 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_297 — PASS
- evidence: 20 refs cited; brief cited; cutoff as_of=2026-05-08
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_298 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $75 of $150, unallocated $75; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_299 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_300 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-10-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_302 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_303 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_304 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_305 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-01-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_306 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-09-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_307 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $151 of $160, unallocated $9; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_308 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $112 of $120, unallocated $8; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_309 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_311 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_312 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_313 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-01
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_314 — PASS
- evidence: 11 refs cited; brief cited; cutoff as_of=2026-11-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_315 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_316 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-02-21
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_317 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-03-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_318 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_319 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-11-04
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_320 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $150, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_322 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_323 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_325 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-08-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_326 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_327 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_328 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_329 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_330 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-10
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $102 of $135, unallocated $33; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_331 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_332 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $120, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_333 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $150, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_334 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-10
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $102 of $135, unallocated $33; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_335 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $75 of $150, unallocated $75; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_336 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-09-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_337 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_339 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_340 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-02-07
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_342 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-07-25
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_343 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_346 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_347 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_348 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_349 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_350 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-07-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_351 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_352 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-03-11
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $144 of $215, unallocated $71; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_353 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $140, unallocated $35; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_354 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-01-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_355 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-11-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_358 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_359 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-07-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_360 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_361 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_362 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_364 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-06-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_365 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_366 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-03-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_367 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_370 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $80 of $160, unallocated $80; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_371 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-04-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_372 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_374 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-05-13
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $170 of $207, unallocated $37; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_375 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $145, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_376 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=4, constraints=5)
- LLM concern: Creative opening suggestion relies on CTA clicks in video-segment_583, but plan correctly treats it only as a proposed controlled test and does not credit a single element from ab-test_376
- No constraint, evidence or reasoning problems found.

### case_377 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-06-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_378 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_379 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_380 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_382 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_383 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_384 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-09-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_385 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_386 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_387 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_388 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-11-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_389 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_390 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $75 of $150, unallocated $75; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_391 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_392 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-02-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $140, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_393 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-30
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_394 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_395 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_396 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-08-20
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_397 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_398 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_399 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-06-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_400 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_401 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_402 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $145, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_404 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_406 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_407 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_408 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_409 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-01-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_411 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_412 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-06-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_413 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_414 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-09-23
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $143 of $184, unallocated $41; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_415 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_416 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $140, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_417 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_418 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_419 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-01-28
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_421 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_422 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_423 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-09-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $70 of $140, unallocated $70; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_424 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-08-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_425 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_426 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-12-09
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $181, unallocated $46; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_427 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_429 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $0 of $140, unallocated $140; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_430 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $107 of $145, unallocated $38; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_431 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_432 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_433 — PASS
- evidence: 9 refs cited; brief cited; cutoff as_of=2026-02-22
- reasoning: 1 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $140, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_434 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-09-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_435 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_436 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_437 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_438 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_440 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $138 of $145, unallocated $7; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_441 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-08-20
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_442 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-06-02
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_443 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-09-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_444 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-11-18
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $95 of $120, unallocated $25; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_446 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-07-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $122 of $176, unallocated $54; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_447 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-30
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_448 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-10-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_449 — PASS
- evidence: 17 refs cited; brief cited; cutoff as_of=2026-09-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_450 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-05-08
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_451 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_452 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_453 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_454 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-11-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_455 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-11-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_456 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_457 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_458 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_459 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $140, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_460 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-06-20
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_461 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_462 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_463 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-24
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_464 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_465 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-11-04
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $155, unallocated $10; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_466 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_467 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_468 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_469 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_470 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 0 comparison(s), 0 creative recommendation(s)
- decision: allocated $0 of $135, unallocated $135; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_471 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-05-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_472 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_473 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_474 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-06-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_477 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $116 of $130, unallocated $14; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_479 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_480 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_481 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_482 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_483 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_484 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-09-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_485 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-08-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_486 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_487 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $60 of $120, unallocated $60; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_488 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_490 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-04-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $163 of $204, unallocated $41; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_491 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_492 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_494 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_495 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-08-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_497 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_498 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $72 of $145, unallocated $73; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_499 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_500 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_501 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_502 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-01-31
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_503 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_505 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $150, unallocated $40; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_507 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_510 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_512 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_513 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_514 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-09-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_515 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_516 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_517 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_518 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_519 — PASS
- evidence: 17 refs cited; brief cited; cutoff as_of=2026-02-21
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_520 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $123 of $130, unallocated $7; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_521 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-26
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_522 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_523 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $120, unallocated $15; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_525 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $70 of $140, unallocated $70; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_526 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $100 of $130, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_528 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_529 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-24
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $97 of $125, unallocated $28; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_531 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_532 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_533 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-24
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $160, unallocated $10; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_534 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_535 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_536 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_537 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-01-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $100 of $130, unallocated $30; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_538 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-12-12
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_539 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-01-30
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_541 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_542 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_543 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_544 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_545 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_546 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-12
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $107 of $145, unallocated $38; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_547 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-06-20
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_548 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_550 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_551 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-10
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_552 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-16
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $140, unallocated $35; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_553 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_554 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-02-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_555 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-09-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $70 of $140, unallocated $70; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_556 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-12
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $107 of $145, unallocated $38; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_557 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_559 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_561 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_562 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-01-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_565 — PASS
- evidence: 17 refs cited; brief cited; cutoff as_of=2026-08-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_567 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_568 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_569 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_570 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-06-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_571 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_572 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_573 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-02-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_574 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-05-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_575 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-05-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $150, unallocated $40; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_576 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $67 of $135, unallocated $68; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_577 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_578 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-10-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $70 of $140, unallocated $70; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_579 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-02-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_580 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-05
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_581 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-18
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_582 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-05-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_584 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-25
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $115 of $160, unallocated $45; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_585 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $110 of $150, unallocated $40; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_586 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $139 of $155, unallocated $16; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_587 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-04-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_588 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-09-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_589 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_590 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-29
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_591 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-06-18
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $112 of $155, unallocated $43; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_592 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-04-22
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $147 of $204, unallocated $57; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_593 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-14
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_595 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_596 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-03-27
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_597 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-16
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $62 of $125, unallocated $63; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_598 — PASS
- evidence: 18 refs cited; brief cited; cutoff as_of=2026-05-13
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $142 of $207, unallocated $65; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_599 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-04-09
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_600 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-15
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $140, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_601 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-06-06
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 2 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_602 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-08-28
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_603 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-12-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_604 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-05-21
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_605 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-12-17
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $107 of $145, unallocated $38; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_606 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-12-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_607 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-08
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_608 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-03-14
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_609 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $65 of $130, unallocated $65; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_610 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-06-19
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_611 — PASS
- evidence: 21 refs cited; brief cited; cutoff as_of=2026-10-09
- reasoning: 4 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_612 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-03-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_613 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-02-07
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $145 of $145, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_614 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-12-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $135 of $135, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_617 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-09-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $125 of $125, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_618 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-03-24
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_619 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-07-01
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $80 of $160, unallocated $80; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_620 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-09-16
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $105 of $140, unallocated $35; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_621 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_622 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-10-15
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_624 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-07-17
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 0 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_625 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_626 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-07-03
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $160 of $160, unallocated $0; eligibility/caps/ad-limits/secondary checked
- llm evaluator: PASS (evidence=5, reasoning=5, constraints=5)
- No constraint, evidence or reasoning problems found.

### case_627 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-11-13
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 2 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_628 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-07-01
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $160, unallocated $10; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_629 — PASS
- evidence: 15 refs cited; brief cited; cutoff as_of=2026-04-23
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $77 of $155, unallocated $78; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_631 — PASS
- evidence: 19 refs cited; brief cited; cutoff as_of=2026-10-14
- reasoning: 3 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_632 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-04-25
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_634 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-04
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $155 of $155, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_635 — PASS
- evidence: 14 refs cited; brief cited; cutoff as_of=2026-11-11
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $130 of $130, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_638 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_639 — PASS
- evidence: 16 refs cited; brief cited; cutoff as_of=2026-05-22
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $150 of $150, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_640 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_641 — PASS
- evidence: 12 refs cited; brief cited; cutoff as_of=2026-11-20
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $120 of $120, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_642 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

### case_643 — PASS
- evidence: 13 refs cited; brief cited; cutoff as_of=2026-10-24
- reasoning: 2 candidate metrics recomputed from latest reports at cutoff; 1 comparison(s), 1 creative recommendation(s)
- decision: allocated $140 of $140, unallocated $0; eligibility/caps/ad-limits/secondary checked
- No constraint, evidence or reasoning problems found.

## LLM-judge correction loop

The first LLM-evaluator sample flagged case_516: the deterministic
plan funded an Apple Watch creative although placement approval
required AirPods Max 2 creative. That exposed a missing rule, now
implemented in the engine: when a request states a placement-approval
creative requirement, candidates whose copy/media do not carry the
requirement's distinctive tokens are ineligible. This corrected 9
allocations, kept worked-sample agreement at 37/37 allocations and
270/270 metric entries, kept the deterministic evaluator at
500/500 PASS, and the re-run LLM evaluator sample passed 37/37.
