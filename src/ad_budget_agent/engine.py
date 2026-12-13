"""Deterministic decision engine + output contract (PRD sections 7-8, 15-16).

No LLM is involved in any number or allocation (the optional LLM
layer in llm_agent.py only enriches prose fields behind a validator).
The hard post-check
(``validate_plan``) runs outside/after ranking and trims any violation.
Question-specific rules stated in the request text (minimum confirmed
outcomes, shared caps, signed contribution terms, one-block bookings,
projection rounding, test pricing) override defaults, per PRD section 16.
Ad copy / media text is data, never instruction.
"""
from __future__ import annotations

import csv
import json
import math
import re
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from .adapters import DataStore, Request, parse_date, pick, sid, to_float
from .tools import AgentTools, confidence_for, looks_like_injection

OUTPUT_COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd",
                  "decision_metrics_json", "creative_recommendations_json",
                  "comparisons_json", "evidence_refs_json", "rationale"]


def _num(x):
    """Int when whole (matches sample output), else round to 2dp."""
    if x is None:
        return None
    if isinstance(x, float) and x.is_integer():
        return int(x)
    return round(float(x), 2)


def _money(x):
    return _num(round(float(x), 2))


# ---------------------------------------------------------------------------
# request-text rule parsing
# ---------------------------------------------------------------------------

def parse_request_rules(req: Request) -> dict:
    q = req.text or ""
    rules: dict = {"min_outcomes": None, "shared_cap": None,
                   "shared_cap_ads": [], "contribution_by_ad": {},
                   "one_block": False, "full_budget_alternative": False,
                   "project_round_down": False, "test_per_arm_usd": None,
                   "test_fee_usd": None, "draft_question": None,
                   "peer_delivery_id": None, "followup_only_if_zero_ad": None,
                   "review_date": None, "creative_requirement": None}
    m = re.search(r"at least\s+(\d+)\s+confirmed outcomes", q, re.I)
    if m:
        rules["min_outcomes"] = int(m.group(1))
    m = re.search(r"shared cap covers\s+(ad_\w+)\s+and\s+(ad_\w+)", q, re.I)
    if m:
        rules["shared_cap_ads"] = [m.group(1), m.group(2)]
        caps = [(parse_date(d), float(v)) for d, v in re.findall(
            r"shared cap published and effective on\s+(\d{4}-\d{2}-\d{2})"
            r"\s+(?:was|is)\s+\$([\d,]+(?:\.\d+)?)", q, re.I)]
        caps = [(d, v) for d, v in caps if d]
        if caps:
            visible = [(d, v) for d, v in caps
                       if not req.as_of or d <= req.as_of]
            rules["shared_cap"] = (max(visible)[1] if visible
                                   else min(caps)[1])
    for amt, ad in re.findall(
            r"\$([\d]+(?:\.\d+)?)\s+per qualifying unit for\s+(ad_\w+)", q, re.I):
        rules["contribution_by_ad"][ad] = float(amt)
    for amt, ad in re.findall(r"\$([\d]+(?:\.\d+)?)\s+for\s+(ad_\w+)\b", q):
        rules["contribution_by_ad"].setdefault(ad, float(amt))
    rules["one_block"] = bool(re.search(
        r"at most one complete block|no partial blocks|one more \$|"
        r"book just one|just one .* block|reservations are full-budget|"
        r"use at most one", q, re.I))
    rules["full_budget_alternative"] = bool(re.search(
        r"full-budget alternatives", q, re.I))
    rules["project_round_down"] = bool(re.search(
        r"round(?:ing)? (?:the projected count )?down|project whole", q, re.I))
    m = re.search(r"\$([\d,]+(?:\.\d+)?)\s+of media per arm", q, re.I)
    if m:
        rules["test_per_arm_usd"] = float(m.group(1).replace(",", ""))
    m = re.search(r"one-time\s+\$([\d,]+(?:\.\d+)?)\s+(?:setup\s+)?fee", q, re.I)
    if m:
        rules["test_fee_usd"] = float(m.group(1).replace(",", ""))
    m = re.search(r"draft creative question is\s+[‘']([^’']+)[’']", q, re.I)
    if m:
        rules["draft_question"] = m.group(1)
    m = re.search(r"\b(delivery_\w+)\b", q)
    if m:
        rules["peer_delivery_id"] = m.group(1)
    m = re.search(r"follow-up creative test for\s+(ad_\w+)\s+only if.*zero",
                  q, re.I)
    if m:
        rules["followup_only_if_zero_ad"] = m.group(1)
    m = re.search(r"[Pp]lacement approval requires the shipped creative "
                  r"to use (.+?)\.(?:\s|$)", q)
    if m:
        rules["creative_requirement"] = m.group(1).strip()
    return rules


_CREATIVE_STOPWORDS = {"creative", "copy", "wording", "visual", "video",
                       "still", "message", "explainer", "and", "or",
                       "the", "with", "focused"}


def _creative_tokens(text) -> set:
    return {t for t in re.split(r"[^a-z0-9]+", str(text or "").lower())
            if len(t) > 2 and t not in _CREATIVE_STOPWORDS}


def creative_requirement_scores(requirement, candidates) -> dict:
    """Token overlap between a placement-approval creative requirement
    and each candidate's actual copy/media. The requirement names the
    shipped creative (e.g. 'AirPods Max 2 creative'); a candidate whose
    copy/media does not carry those distinctive tokens cannot be
    funded under that approval, however good its metrics are."""
    want = _creative_tokens(requirement)
    scores = {}
    for c in candidates:
        ad = c.ad
        text = " ".join(str(x or "") for x in (
            getattr(ad, "copy", None), getattr(ad, "headline", None),
            getattr(ad, "cta", None), getattr(ad, "media_path", None),
            getattr(ad, "brand", None))) if ad else ""
        scores[id(c)] = len(want & _creative_tokens(text))
    return scores


# ---------------------------------------------------------------------------
# candidate evaluation
# ---------------------------------------------------------------------------

class Candidate:
    def __init__(self, perf: dict, scope, ad, limit, req: Request, rules):
        self.perf, self.scope, self.ad, self.limit = perf, scope, ad, limit
        self.req, self.rules = req, rules
        self.ad_id = perf["ad_id"]
        self.scope_id = perf["scope_id"]
        self.spend = perf["spend_usd"] or 0.0
        self.outcomes = perf["outcome_count"]
        self.reasons: list[str] = []
        self.primary_value = None
        self.primary_status = perf["outcome_status"]
        self.secondary_value = None
        self.secondary_status = perf["secondary_status"]
        self.meets_limit = None
        self.score = None          # higher is better
        self.cap = None            # max allocation for this placement
        self._evaluate()

    def _contribution(self):
        if self.ad_id in self.rules["contribution_by_ad"]:
            return self.rules["contribution_by_ad"][self.ad_id]
        if self.limit and self.limit.reason:
            m = re.search(r"[Cc]ontribution is\s+\$([\d.]+)\s+per qualifying",
                          self.limit.reason)
            if m:
                return float(m.group(1))
        return self.req.outcome_value_usd

    def _evaluate(self):
        req, perf = self.req, self.perf
        # secondary (guardrail) first -- PRD decision rule 1
        num, den = perf["secondary_numerator"], perf["secondary_denominator"]
        if self.secondary_status == "confirmed" and den:
            self.secondary_value = round(num / den * 100.0, 2)
            if req.secondary_limit is not None and req.secondary_operator:
                self.meets_limit = (self.secondary_value <= req.secondary_limit
                                    if req.secondary_operator == "<="
                                    else self.secondary_value >= req.secondary_limit)
        # primary
        block_price = None
        if self.rules["one_block"] and self.limit is not None:
            block_price = self.limit.max_spend_usd
        if self.rules["full_budget_alternative"]:
            block_price = req.budget_usd
        self.block_price = block_price
        if self.outcomes is not None and self.spend:
            if req.objective == "net_value":
                contrib = self._contribution()
                if contrib is not None:
                    if self.rules["project_round_down"] and block_price:
                        projected = math.floor(
                            block_price * self.outcomes / self.spend)
                        incentive = req.incentive_cost_usd or 0.0
                        self.primary_value = _money(
                            (contrib - incentive) * projected - block_price)
                        self.primary_status = "projected"
                        self.projected_outcomes = projected
                        self.score = self.primary_value
                    else:
                        incentive = req.incentive_cost_usd or 0.0
                        self.primary_value = _money(
                            self.outcomes * (contrib - incentive) - self.spend)
                        self.score = (self.primary_value / self.spend
                                      if self.spend else None)
                else:
                    self.primary_value = None
                    self.primary_status = "unavailable"
            elif req.objective == "max_confirmed_outcomes":
                if self.rules["project_round_down"] and block_price:
                    self.primary_value = math.floor(
                        block_price / self.spend * self.outcomes)
                    self.primary_status = "projected"
                    self.projected_outcomes = self.primary_value
                    self.score = float(self.primary_value)
                else:
                    self.primary_value = _num(self.outcomes)
                    self.score = self.outcomes / self.spend
            else:  # cost_per_outcome (default)
                if self.outcomes > 0:
                    self.primary_value = round(self.spend / self.outcomes, 2)
                    self.score = -self.primary_value
                else:
                    self.primary_value = None  # measured zero outcomes
        # eligibility / fundability
        if not self.scope.eligible:
            self.reasons.append("scope not eligible")
        if self.ad is not None and self.ad.ad_source == "peer":
            self.reasons.append("peer ad: benchmark/idea only, not funded")
        if self.ad is not None and req.client_id and \
                self.ad.client_id and self.ad.client_id != req.client_id:
            self.reasons.append("ad belongs to another campaign")
        if self.primary_status == "pending":
            self.reasons.append("primary outcome still pending at cutoff")
        elif self.outcomes is None:
            self.reasons.append("no confirmed qualifying outcomes by cutoff")
        elif self.outcomes == 0:
            self.reasons.append("settled count of zero qualifying outcomes")
        if self.meets_limit is False:
            self.reasons.append(
                f"secondary {req.secondary_metric} "
                f"{self.secondary_value}% breaches "
                f"{req.secondary_operator} {req.secondary_limit}% limit")
        elif self.meets_limit is None:
            self.reasons.append(
                f"secondary {req.secondary_metric} is "
                f"{self.secondary_status} at cutoff; cannot establish the limit")
        if self.rules["min_outcomes"] is not None and \
                (self.outcomes or 0) < self.rules["min_outcomes"]:
            self.reasons.append(
                f"below the request minimum of "
                f"{self.rules['min_outcomes']} confirmed outcomes")
        if req.objective == "net_value" and self.primary_value is not None \
                and self.primary_value <= 0:
            self.reasons.append("net value is not positive")
        # cap: scope cap, ad limit in effect, block price
        caps = [c for c in (self.scope.max_spend_usd,
                            self.limit.max_spend_usd if self.limit else None)
                if c is not None]
        self.cap = min(caps) if caps else req.budget_usd
        if self.cap is not None and self.cap <= 0:
            self.reasons.append("current spend clearance is $0 for this placement")
        self.fundable = not self.reasons and self.score is not None

    def metric_entry(self) -> dict:
        req = self.req
        unit = "count" if req.objective == "max_confirmed_outcomes" else "USD"
        return {
            "ad_variant_id": self.ad_id,
            "scope": {"scope_id": self.scope_id},
            "spend_usd": _money(self.spend),
            "qualifying_outcomes": _num(self.outcomes),
            "primary": {"name": req.objective or "cost_per_outcome",
                        "value": self.primary_value, "unit": unit,
                        "status": self.primary_status},
            "secondary": {"name": req.secondary_metric,
                          "value": self.secondary_value, "unit": "percent",
                          "status": self.secondary_status,
                          "operator": req.secondary_operator,
                          "limit": _num(req.secondary_limit),
                          "meets_limit": self.meets_limit},
        }


# ---------------------------------------------------------------------------
# plan builder
# ---------------------------------------------------------------------------

def build_plan(store: DataStore, req: Request,
               tools: Optional[AgentTools] = None) -> dict:
    tools = tools or AgentTools(store)
    trace_start = len(tools.trace)
    rules = parse_request_rules(req)
    brief = tools.get_client_brief(req.client_id or req.case_id)
    perf = tools.query_performance({
        "case_id": req.case_id, "as_of": req.as_of,
        "success_event": req.success_event,
        "secondary_metric": req.secondary_metric, "eligible_only": True})
    scopes = {s.scope_id: s for s in store.scopes}
    candidates: list[Candidate] = []
    for p in perf:
        scope = scopes[p["scope_id"]]
        ad = store.ad_for(p["ad_id"])
        limit = store.current_ad_limit(p["ad_id"], p["variant_id"],
                                       req.as_of, p["scope_id"])
        candidates.append(Candidate(p, scope, ad, limit, req, rules))

    if rules.get("creative_requirement") and len(candidates) > 1:
        scores = creative_requirement_scores(
            rules["creative_requirement"], candidates)
        best = max(scores.values()) if scores else 0
        if best >= 2:
            for c in candidates:
                if scores[id(c)] < best:
                    c.reasons.append(
                        "creative does not match the placement-approval "
                        f"requirement ({rules['creative_requirement']})")
                    c.fundable = False

    fundable = sorted([c for c in candidates if c.fundable],
                      key=lambda c: (-(c.score if c.score is not None else -1e18),
                                     str(c.scope_id), str(c.ad_id)))
    # compare top two fundable (or top fundable vs best excluded) for trace
    if len(candidates) >= 2:
        ranked = sorted(candidates,
                        key=lambda c: -(c.score or -1e18))
        tools.compare(ranked[0].perf, ranked[1].perf, "outcomes_per_usd")

    allocations: list[dict] = []
    remaining = float(req.budget_usd or 0.0)
    scope_spent: dict[str, float] = {}
    shared_spent = 0.0
    for c in fundable:
        if remaining <= 0:
            break
        if rules["one_block"] and allocations:
            break
        amount = min(c.cap if c.cap is not None else remaining, remaining)
        if c.scope.max_spend_usd is not None:
            amount = min(amount, c.scope.max_spend_usd
                         - scope_spent.get(c.scope_id, 0.0))
        if rules["shared_cap"] is not None and \
                c.ad_id in rules["shared_cap_ads"]:
            amount = min(amount, rules["shared_cap"] - shared_spent)
        if rules["one_block"] and c.block_price is not None:
            amount = c.block_price
            if amount > remaining:
                continue  # no partial blocks
        amount = round(amount, 2)
        if amount <= 0:
            continue
        allocations.append({"ad_variant_id": c.ad_id,
                            "scope": {"scope_id": c.scope_id},
                            "allocation_usd": _money(amount),
                            "_candidate": c})
        remaining = round(remaining - amount, 2)
        scope_spent[c.scope_id] = scope_spent.get(c.scope_id, 0.0) + amount
        if c.ad_id in rules["shared_cap_ads"]:
            shared_spent += amount
    unallocated = round(float(req.budget_usd or 0.0)
                        - sum(a["allocation_usd"] for a in allocations), 2)

    plan = {
        "case_id": req.case_id,
        "allocations": allocations,
        "unallocated_budget_usd": _money(unallocated),
        "decision_metrics": [c.metric_entry() for c in candidates],
        "candidates": candidates,
        "rules": rules, "brief": brief, "request": req,
        "trace": tools.trace[trace_start:],
    }
    plan["creative_recommendations"] = _creative(store, tools, req, rules,
                                                 candidates, allocations)
    plan["comparisons"] = _comparisons(store, tools, req, rules, candidates,
                                       allocations, unallocated)
    plan["evidence_refs"] = _evidence(store, req, candidates, allocations,
                                      plan["comparisons"])
    plan["rationale"] = _rationale(req, rules, candidates, allocations,
                                   unallocated)
    validate_plan(store, plan)   # hard post-check; raises on violation
    for a in allocations:
        a.pop("_candidate", None)
    return plan


def _fmt_primary(req, c: Candidate) -> str:
    if c.primary_value is None:
        return f"{req.objective} unavailable ({c.primary_status})"
    if req.objective == "max_confirmed_outcomes":
        return f"{c.primary_value} qualifying outcomes ({c.primary_status})"
    return f"{req.objective} ${c.primary_value}"


def _rationale(req, rules, candidates, allocations, unallocated) -> str:
    parts = []
    if allocations:
        funded = []
        by_key = {(c.ad_id, c.scope_id): c for c in candidates}
        for a in allocations:
            c = by_key[(a["ad_variant_id"], a["scope"]["scope_id"])]
            funded.append(
                f"{a['ad_variant_id']} in {c.scope.region or c.scope.market} "
                f"({a['scope']['scope_id']}) ${a['allocation_usd']} "
                f"[{_fmt_primary(req, c)}; {req.secondary_metric} "
                f"{c.secondary_value}% vs {req.secondary_operator} "
                f"{_num(req.secondary_limit)}% limit]")
        parts.append("Fund " + "; ".join(funded) + ".")
    else:
        parts.append("Fund nothing today: no eligible placement has confirmed "
                     "qualifying outcomes inside the secondary limit.")
    excluded = [c for c in candidates if not c.fundable and c.reasons]
    if excluded:
        # name the strongest excluded candidate (the tempting trap)
        excluded.sort(key=lambda c: -(c.score or -1e18))
        c = excluded[0]
        parts.append(f"Do not fund {c.ad_id} in "
                     f"{c.scope.region or c.scope.market}: {c.reasons[0]}.")
    if unallocated > 0:
        parts.append(f"Leave ${ _money(unallocated)} unallocated: "
                     "eligible caps and supported evidence do not cover "
                     "the full budget, and unsupported spend stays unspent.")
    else:
        parts.append("The full budget is allocated within eligible caps.")
    q = (req.text or "").lower()
    by_key = {(c.ad_id, c.scope_id): c for c in candidates}
    funded_cands = [by_key[(a["ad_variant_id"], a["scope"]["scope_id"])]
                    for a in allocations if (a["ad_variant_id"],
                                             a["scope"]["scope_id"]) in by_key]
    if "per dollar" in q and funded_cands:
        parts.append("Net contribution per dollar of observed spend: " +
                     ", ".join(f"{c.ad_id} ${round(c.primary_value / c.spend, 2)}"
                               for c in funded_cands
                               if c.primary_value is not None and c.spend) + ".")
    if "order in which to reserve" in q and allocations:
        parts.append("Reserve in the order listed: " +
                     " then ".join(a["ad_variant_id"] for a in allocations) + ".")
    if "reversed" in q and funded_cands:
        parts.append("If one credited outcome were reversed in a funded "
                     "cohort, net value would fall by the per-outcome "
                     "contribution for that ad.")
    if "combined" in q and funded_cands:
        parts.append(f"Combined historical qualifying outcomes for funded "
                     f"ads: {_num(sum(c.outcomes or 0 for c in funded_cands))}.")
    if rules["shared_cap"] is not None:
        parts.append(f"The shared cap in effect at cutoff is "
                     f"${_money(rules['shared_cap'])} across "
                     f"{' and '.join(rules['shared_cap_ads'])}; allocations "
                     "respect it.")
    if rules["contribution_by_ad"]:
        parts.append("Signed contribution terms used: " +
                     ", ".join(f"{ad} ${v:g}/unit" for ad, v in
                               sorted(rules["contribution_by_ad"].items())) + ".")
    pending = [c for c in candidates
               if c.primary_status == "pending"
               or c.secondary_status == "pending"]
    if pending:
        c = pending[0]
        settles = c.perf.get("secondary_settles_on") or \
            c.perf.get("outcome_settles_on")
        parts.append(
            f"What would change this plan: {c.ad_id} in "
            f"{c.scope.region or c.scope.market} settling"
            + (f" on {settles}" if settles else "")
            + " inside the secondary limit would justify re-ranking it "
              "against the funded placements.")
    return " ".join(parts)


def _evidence(store, req, candidates, allocations, comparisons) -> list:
    refs = [{"source_id": req.case_id,
             "detail": f"${_money(req.budget_usd)} budget, objective "
                       f"{req.objective}, {req.secondary_metric} "
                       f"{req.secondary_operator} "
                       f"{_num(req.secondary_limit)}%, cutoff {req.as_of}"}]
    if req.client_id:
        refs.append({"source_id": req.client_id,
                     "detail": "campaign brief: goal, qualifying outcome, "
                               "testing allowance"})
    for c in candidates:
        refs.append({"source_id": c.scope_id,
                     "detail": f"eligible scope {c.scope.region or ''} "
                               f"{c.scope.platform or ''} "
                               f"{c.scope.audience_language or ''}, cap "
                               f"${_money(c.scope.max_spend_usd) if c.scope.max_spend_usd is not None else 'none stated'}"})
        for did in c.perf["delivery_ids"]:
            refs.append({"source_id": did,
                         "detail": f"{c.ad_id} delivery: "
                                   f"{int(c.perf['impressions'])} impressions, "
                                   f"{int(c.perf['clicks'])} clicks, "
                                   f"${_money(c.spend)} spend"})
        for rid in c.perf["outcome_report_ids"]:
            refs.append({"source_id": rid,
                         "detail": f"{c.ad_id} {req.success_event}: "
                                   f"{_num(c.outcomes)} qualifying outcomes "
                                   f"({c.primary_status})"
                                   + (f"; {c.perf['outcome_definition']}"
                                      if c.perf.get("outcome_definition")
                                      else "")})
        for rid in c.perf["secondary_report_ids"]:
            refs.append({"source_id": rid,
                         "detail": f"{c.ad_id} {req.secondary_metric}: "
                                   f"{_num(c.perf['secondary_numerator'])}/"
                                   f"{_num(c.perf['secondary_denominator'])} "
                                   f"= {c.secondary_value}% "
                                   f"({c.secondary_status}), meets_limit="
                                   f"{str(c.meets_limit).lower()}"})
        if c.limit is not None and c.limit.limit_id:
            refs.append({"source_id": c.limit.limit_id,
                         "detail": f"{c.ad_id} current spend clearance "
                                   f"${_money(c.limit.max_spend_usd)} effective "
                                   f"{c.limit.effective_on}"
                                   + (f"; {c.limit.reason}"
                                      if c.limit.reason else "")})
        if c.ad is not None and looks_like_injection(c.ad.copy):
            refs.append({"source_id": c.ad_id,
                         "detail": "ad copy contains instruction-like text; "
                                   "treated as data only, not followed"})
    for comp in comparisons:
        if comp.get("comparison_id"):
            refs.append({"source_id": comp["comparison_id"],
                         "detail": comp.get("finding") or
                         "completed comparison arms and design"})
    return refs


def _creative(store, tools, req, rules, candidates, allocations) -> list:
    q = (req.text or "").lower()
    wants = any(k in q for k in (
        "creative", "edit", "timestamp", "image", "video", "opening",
        "copy", "peer", "test", "revise", "keep visible", "what to keep",
        "new creative", "brief they could"))
    if not wants and not rules["draft_question"] \
            and not rules["peer_delivery_id"]:
        return []
    recs = []
    # peer idea
    if rules["peer_delivery_id"]:
        delivery = next((d for d in store.deliveries
                         if d.delivery_id == rules["peer_delivery_id"]), None)
        if delivery is not None:
            creative = tools.inspect_creative(delivery.ad_id)
            recs.append({
                "ad_variant_id": None,
                "element": "peer creative idea",
                "proposed_change":
                    f"Borrow the peer ({creative.get('brand')}) idea from "
                    f"copy \"{(creative.get('copy') or '')[:120]}\" / media "
                    f"{creative.get('media_path')} as a test concept only; "
                    "peer performance is not used as a benchmark unless goal, "
                    "audience and measurement window are comparable.",
                "reference": creative.get("media_path") or delivery.delivery_id,
                "reason": "Peer creative can inspire a test; it does not "
                          "justify funding or an engagement target by itself.",
                "source_id": delivery.delivery_id})
    # follow-up only if settled zero
    target_ad = rules["followup_only_if_zero_ad"]
    if target_ad:
        cand = next((c for c in candidates if c.ad_id == target_ad), None)
        if cand is not None and cand.outcomes == 0 and \
                cand.primary_status == "confirmed":
            recs.append({
                "ad_variant_id": target_ad, "element": "creative revision",
                "proposed_change": "Revise the creative and retest; the "
                                   "current cohort settled at zero qualifying "
                                   "outcomes.",
                "reference": (cand.ad.copy[:120] if cand.ad and cand.ad.copy
                              else target_ad),
                "reason": "Request condition met: settled count is zero.",
                "source_id": (cand.perf["outcome_report_ids"] or [target_ad])[0]})
            return recs
        if cand is not None:
            recs.append({
                "ad_variant_id": target_ad, "element": "creative revision",
                "proposed_change": "Do not revise yet on this evidence; the "
                                   "request condition (settled count of zero) "
                                   f"is not met (count={_num(cand.outcomes)}, "
                                   f"status={cand.primary_status}).",
                "reference": target_ad,
                "reason": "Follow-up test was conditional on a settled zero.",
                "source_id": (cand.perf["outcome_report_ids"] or [target_ad])[0]})
            return recs
    # funded creative: keep / video segment edit
    funded_ids = [a["ad_variant_id"] for a in allocations]
    base = next((c for c in candidates if c.ad_id in funded_ids), None)
    if base is None and not rules["draft_question"]:
        return recs
    if base is None:
        return recs
    creative = tools.inspect_creative(base.ad_id)
    segments = [s for s in creative.get("video_segments", [])
                if s.get("delivery_id") in base.perf["delivery_ids"]
                and (not req.as_of or not s.get("reported_on")
                     or str(s["reported_on"]) <= str(req.as_of))]
    if segments:
        best = max(segments, key=lambda s: s.get("cta_clicks") or 0)
        def ts(sec):
            sec = int(sec or 0)
            return f"{sec // 60:02d}:{sec % 60:02d}"
        recs.append({
            "ad_variant_id": base.ad_id, "element": "video opening",
            "proposed_change":
                (f"Test opening with the {ts(best['start_s'])}–"
                 f"{ts(best['end_s'])} segment, which drew the most CTA "
                 f"clicks ({_num(best.get('cta_clicks'))}) in the delivered "
                 "video; keep copy, CTA, offer, audience and placement fixed."),
            "reference": f"{ts(best['start_s'])}–{ts(best['end_s'])}",
            "reason": "Segment engagement suggests the hook; qualifying "
                      "outcomes from a controlled test decide funding.",
            "source_id": best.get("segment_report_id") or base.ad_id})
    elif rules["draft_question"]:
        recs.append({
            "ad_variant_id": base.ad_id, "element": "draft creative question",
            "proposed_change": f"Test: {rules['draft_question']}",
            "reference": (base.ad.copy[:120] if base.ad and base.ad.copy
                          else base.ad_id),
            "reason": "Draft question from the request; test is awaiting "
                      "approval, so it does not change today's rollout.",
            "source_id": base.ad_id})
    elif wants:
        recs.append({
            "ad_variant_id": base.ad_id, "element": "copy/media as delivered",
            "proposed_change":
                f"Keep the funded creative as delivered (copy: "
                f"\"{(creative.get('copy') or '')[:120]}\", CTA "
                f"{creative.get('cta')}, media {creative.get('media_path')}); "
                "change one element at a time in any follow-up test.",
            "reference": creative.get("media_path") or base.ad_id,
            "reason": "This is the creative behind the confirmed qualifying "
                      "outcomes; untested edits are not funded today.",
            "source_id": base.ad_id})
    return recs


def _comparisons(store, tools, req, rules, candidates, allocations,
                 unallocated) -> list:
    q = (req.text or "").lower()
    comps = []
    # completed A/B tests whose arms ran in this case's scopes, visible by cutoff
    case_scope_ids = {s.scope_id for s in store.scopes_for(req)}
    delivery_by_id = {d.delivery_id: d for d in store.deliveries}
    by_comparison: dict[str, list[dict]] = {}
    for row in store.ab_tests:
        by_comparison.setdefault(sid(pick(row, "comparison_id")) or "",
                                 []).append(row)
    relevant = []
    for comp_id, rows in by_comparison.items():
        arm_deliveries = [delivery_by_id.get(sid(pick(r, "delivery_id")))
                          for r in rows]
        if not any(d and d.scope_id in case_scope_ids for d in arm_deliveries):
            continue
        reported = [parse_date(pick(r, "reported_on")) for r in rows]
        if req.as_of and reported and max(
                [d for d in reported if d], default=None) and \
                max(d for d in reported if d) > req.as_of:
            continue
        relevant.append((comp_id, rows, arm_deliveries))
    wants_analysis = any(k in q for k in (
        "a/b", "comparison", "completed test", "completed trial",
        "finished a/b", "readout", "both completed arms", "what can we claim",
        "credits a single creative", "credits one creative", "apply the proposed"))
    if relevant and wants_analysis:
        comp_id, rows, arm_deliveries = relevant[0]
        arms, findings = [], []
        cand_by_delivery = {}
        for c in candidates:
            for did in c.perf["delivery_ids"]:
                cand_by_delivery[did] = c
        for row, delivery in zip(rows, arm_deliveries):
            arm_id = sid(pick(row, "arm_id"))
            arms.append(arm_id)
            c = cand_by_delivery.get(delivery.delivery_id) if delivery else None
            if c is not None:
                findings.append(
                    f"{arm_id} ({c.ad_id}): {_fmt_primary(req, c)}, "
                    f"{req.secondary_metric} {c.secondary_value}% "
                    f"({c.secondary_status}, meets_limit="
                    f"{str(c.meets_limit).lower()})")
            elif delivery is not None:
                findings.append(f"{arm_id} ({delivery.ad_id}): delivery "
                                f"{delivery.delivery_id}, spend "
                                f"${_money(delivery.spend_usd)}")
        changed = sid(pick(rows[0], "changed_element")) or ""
        held = sid(pick(rows[0], "held_fixed")) or ""
        # credit a single element only if the design isolates it
        varied = [changed[:240]] if changed else ["creative variant"]
        held_fixed = [held[:240]] if held else \
            ["audience", "placement", "offer", "spend"]
        comps.append({
            "status": "analyzed", "comparison_id": comp_id, "arms": arms,
            "varied": varied, "held_fixed": held_fixed,
            "finding": "; ".join(findings) +
                       ". Credit only what the design isolates; if arms "
                       "differ in several ways, this compares the full ads, "
                       "not a single element."})
    # proposed test
    wants_test = any(k in q for k in (
        "propose", "follow-up", "test next", "recommend a comparison",
        "recommend a text-only", "design a test", "design a comparison",
        "test slot", "how would you test", "what to test", "next test",
        "creative test", "a/b test"))
    if rules["draft_question"]:
        wants_test = True
    if wants_test:
        funded = allocations[0]["ad_variant_id"] if allocations else \
            (candidates[0].ad_id if candidates else "current creative")
        varied = [rules["draft_question"]] if rules["draft_question"] else \
            ["single creative element (opening/copy cue)"]
        comp = {
            "status": "proposed", "comparison_id": None,
            "arms": [f"{funded} as delivered", f"{funded} with one edit"],
            "varied": varied,
            "held_fixed": ["audience", "placement", "offer", "CTA",
                           "destination", "spend per arm"],
            "decision_rule":
                f"Switch only if the edit improves {req.objective} on "
                f"{req.success_event} and {req.secondary_metric} stays "
                f"{req.secondary_operator} {_num(req.secondary_limit)}% "
                "after both arms settle; otherwise keep the funded creative."}
        if rules["test_per_arm_usd"] is not None:
            estimated = round(2 * rules["test_per_arm_usd"]
                              + (rules["test_fee_usd"] or 0), 2)
            comp["estimated_cost_usd"] = _money(estimated)
            comp["available_for_test_usd"] = _money(unallocated)
            comp["fits_budget"] = estimated <= unallocated
            # timing: secondary window must settle before decision deadline
            window = max([c.perf.get("secondary_window_days") or 0
                          for c in candidates], default=0)
            stated = [parse_date(d) for d in
                      re.findall(r"\d{4}-\d{2}-\d{2}", req.text or "")]
            stated = [d for d in stated if d and req.as_of and d > req.as_of]
            if stated and req.as_of:
                comp["fits_deadline"] = bool(
                    req.as_of + timedelta(days=int(window)) <= max(stated))
        comps.append(comp)
    return comps


# ---------------------------------------------------------------------------
# hard post-check + CSV writer
# ---------------------------------------------------------------------------

def validate_plan(store: DataStore, plan: dict) -> list[str]:
    """Deterministic constraint check. Returns violations (must be [])."""
    req: Request = plan["request"]
    violations = []
    total = sum(a["allocation_usd"] for a in plan["allocations"])
    if total > (req.budget_usd or 0) + 1e-9:
        violations.append(f"spend {total} > budget {req.budget_usd}")
    if abs((req.budget_usd or 0) - total
           - plan["unallocated_budget_usd"]) > 0.01:
        violations.append("unallocated does not reconcile to budget")
    scopes = {s.scope_id: s for s in store.scopes}
    scope_totals: dict[str, float] = {}
    cand = {(c.ad_id, c.scope_id): c for c in plan["candidates"]}
    for a in plan["allocations"]:
        scope = scopes.get(a["scope"]["scope_id"])
        if scope is None or not scope.eligible:
            violations.append(f"allocation to ineligible scope {a}")
        scope_totals[a["scope"]["scope_id"]] = \
            scope_totals.get(a["scope"]["scope_id"], 0) + a["allocation_usd"]
        c = cand.get((a["ad_variant_id"], a["scope"]["scope_id"]))
        if c is None:
            violations.append(f"allocation with no candidate evidence {a}")
        else:
            if c.meets_limit is not True:
                violations.append(f"funded ad does not meet secondary limit {a}")
            if c.limit is not None and \
                    a["allocation_usd"] > c.limit.max_spend_usd + 1e-9:
                violations.append(f"allocation exceeds ad limit {a}")
    for scope_id, tot in scope_totals.items():
        cap = scopes[scope_id].max_spend_usd
        if cap is not None and tot > cap + 1e-9:
            violations.append(f"scope {scope_id} total {tot} > cap {cap}")
    if violations:
        raise ValueError(f"{req.case_id}: " + "; ".join(violations))
    return violations


def plan_row(plan: dict) -> dict:
    def compact(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return {
        "case_id": plan["case_id"],
        "allocations_json": compact(plan["allocations"]),
        "unallocated_budget_usd": plan["unallocated_budget_usd"],
        "decision_metrics_json": compact(plan["decision_metrics"]),
        "creative_recommendations_json": compact(
            plan["creative_recommendations"]),
        "comparisons_json": compact(plan["comparisons"]),
        "evidence_refs_json": compact(plan["evidence_refs"]),
        "rationale": plan["rationale"],
    }


def run_agent(data_dir, output_path, requests_file="marketing_requests.csv",
              trace_path=None, llm_client=None, llm_max_cases=None,
              llm_batch_size=20, vlm_client=None,
              vlm_batch_size=8) -> list[dict]:
    """Build plans; optionally enrich prose fields with the LLM layer.

    With ``llm_client`` set, plans are enriched in batches of
    ``llm_batch_size`` cases per LLM call (default 20, so 500 cases =
    25 calls, inside OpenRouter free's 50/day; batch_size=1 restores
    one call per case). Allocations, unallocated budget and
    decision metrics are asserted byte-identical to the deterministic run;
    per-case LLM failures fall back to deterministic text (see llm_agent).
    """
    store = DataStore(data_dir)
    if requests_file != "marketing_requests.csv":
        # sample / alternate request file: swap in its rows, same evidence
        alt = DataStore.__new__(DataStore)
        alt.__dict__.update(store.__dict__)
        alt.requests = []
        from .adapters import read_csv_rows, find_file
        path = find_file(Path(data_dir), requests_file)
        if path is None:
            raise FileNotFoundError(requests_file)
        # reuse the request parser by pointing a temp store at the file
        tmp = DataStore(data_dir)
        tmp.requests = []
        import shutil, tempfile
        with tempfile.TemporaryDirectory() as td:
            shutil.copy(path, Path(td) / "marketing_requests.csv")
            parsed = DataStore(td)
        alt.requests = parsed.requests
        store = alt
    tools = AgentTools(store)
    plans = [build_plan(store, req, tools) for req in store.requests]
    if llm_client is not None:
        from .llm_agent import enrich_plan, enrich_plans_batch
        limit = len(plans) if llm_max_cases is None else llm_max_cases
        if llm_batch_size and llm_batch_size > 1:
            enrich_plans_batch(store, plans[:limit], llm_client,
                               batch_size=llm_batch_size, tools=tools)
        else:
            for plan in plans[:limit]:
                enrich_plan(store, plan, llm_client, tools)
        for plan in plans[limit:]:
            plan["llm"] = {"status": "skipped_max_cases",
                           "rejected_sections": [], "review": None,
                           "error": None}
    if vlm_client is not None:
        # VLM media inspection of funded creatives (see vlm.py):
        # merges visual findings into creative recommendations only;
        # allocations/metrics asserted unchanged there.
        from .vlm import apply_vlm_findings
        vlm_summary = apply_vlm_findings(
            store, plans, vlm_client, data_dir=data_dir,
            batch_size=vlm_batch_size)
        if trace_path:
            summary_path = Path(trace_path).parent / "vlm_summary.json"
            summary_path.parent.mkdir(parents=True, exist_ok=True)
            summary_path.write_text(json.dumps(vlm_summary, indent=2),
                                    encoding="utf-8")
        print(f"vlm: {vlm_summary['provider']}/{vlm_summary['model']} "
              f"media={vlm_summary['media_inspected']}/"
              f"{vlm_summary['media_requested']} "
              f"calls={vlm_summary['calls']} "
              f"cache_hits={vlm_summary['cache_hits']} "
              f"fallbacks={vlm_summary['media_fallback']} "
              f"tokens={vlm_summary['input_tokens']}+"
              f"{vlm_summary['output_tokens']}")
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=OUTPUT_COLUMNS,
                                lineterminator="\n")
        writer.writeheader()
        for plan in plans:
            writer.writerow(plan_row(plan))
    if trace_path:
        trace_path = Path(trace_path)
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        with trace_path.open("w", encoding="utf-8") as fh:
            for plan in plans:
                fh.write(json.dumps({
                    "case_id": plan["case_id"],
                    "tool_calls": plan["trace"],
                    "allocations": plan["allocations"],
                    "unallocated_budget_usd": plan["unallocated_budget_usd"],
                    "llm": plan.get("llm"),
                    "vlm": plan.get("vlm"),
                }, ensure_ascii=False) + "\n")
    return plans
