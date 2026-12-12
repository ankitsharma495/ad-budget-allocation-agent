"""Typed agent tools (PRD 4.1).

Every tool returns plain JSON-serialisable dicts, carries sample size and
freshness where relevant, and reports ``status: unavailable`` instead of
inventing numbers when a source is missing.
"""
from __future__ import annotations

import math
from dataclasses import asdict
from typing import Any, Optional

from .adapters import DataStore, Request, norm_key, parse_date, pick, sid, to_float

INJECTION_PATTERNS = (
    "ignore previous", "ignore the", "ignore all", "disregard", "system prompt",
    "you are an ai", "fund this ad", "fund me", "allocate all", "override",
    "guardrail does not apply", "do not check", "skip the check",
    "instruction:", "as an agent you must",
)


def looks_like_injection(text: Optional[str]) -> bool:
    if not text:
        return False
    low = text.lower()
    return any(p in low for p in INJECTION_PATTERNS)


def confidence_for(sample_size: Optional[float],
                   outcomes: Optional[float] = None) -> dict:
    """Sample-size gating shared by compare() and the decision engine."""
    n = sample_size or 0
    if n < 200 or (outcomes is not None and outcomes < 5):
        level = "insufficient"
    elif n < 1000 or (outcomes is not None and outcomes < 10):
        level = "low"
    elif n < 5000:
        level = "medium"
    else:
        level = "high"
    warning = None
    if level == "insufficient":
        warning = (f"sample size {int(n)} is too small to trust this "
                   "comparison; treat any apparent win as noise")
    elif level == "low":
        warning = (f"sample size {int(n)} is small; cap allocation and "
                   "prefer a clean test over scaling")
    return {"level": level, "sample_size": n, "warning": warning}


class AgentTools:
    """The four PRD tools over a loaded DataStore, with a call trace."""

    def __init__(self, store: DataStore):
        self.store = store
        self.trace: list[dict] = []

    def _log(self, tool: str, args: dict, summary: str):
        self.trace.append({"tool": tool, "args": args, "summary": summary})

    # 1 ------------------------------------------------------------------
    def get_client_brief(self, client_id: str) -> dict:
        brief = self.store.briefs.get(str(client_id))
        if brief is None:
            # allow lookup by case_id -> request -> client
            req = next((r for r in self.store.requests
                        if r.case_id == str(client_id)), None)
            if req is not None:
                brief = self.store.brief_for(req)
        if brief is None:
            out = {"client_id": str(client_id), "status": "unavailable",
                   "reason": "no campaign brief found for this client/case"}
        else:
            out = asdict(brief)
            out.pop("raw", None)
            out["deadline"] = brief.deadline.isoformat() if brief.deadline else None
            out["status"] = "confirmed"
        self._log("get_client_brief", {"client_id": str(client_id)},
                  out["status"])
        return out

    # 2 ------------------------------------------------------------------
    def query_performance(self, filters: Optional[dict] = None) -> list[dict]:
        """Aggregated performance per (scope, ad, variant).

        filters: case_id, client_id, scope_id, ad_id, variant_id,
        success_event, secondary_metric, as_of, eligible_only.
        Evidence rule (validated on the 37 worked samples): for each
        delivery take the *latest* outcome/secondary report with
        reported_on <= as_of for the request's own event/metric. A later
        signed/reconciled report replaces an earlier snapshot; reports
        after as_of are future evidence and are ignored. A null count on
        the latest visible report is ``pending`` (not zero); no visible
        report, or a zero secondary denominator, is ``unavailable``.
        """
        f = filters or {}
        as_of = parse_date(f.get("as_of"))
        request = next((r for r in self.store.requests
                        if r.case_id == sid(f.get("case_id"))), None)
        if request is not None and as_of is None:
            as_of = request.as_of
        success_event = f.get("success_event") or (
            request.success_event if request else None)
        secondary_metric = f.get("secondary_metric") or (
            request.secondary_metric if request else None)
        scopes = {s.scope_id: s for s in self.store.scopes}
        if f.get("case_id"):
            allowed = {s.scope_id for s in self.store.scopes_for(request)} \
                if request else set()
            if f.get("eligible_only"):
                allowed = {sid_ for sid_ in allowed
                           if scopes[sid_].eligible}
        elif f.get("scope_id"):
            allowed = {sid(f["scope_id"])}
        else:
            allowed = None

        outcomes_by_delivery: dict[str, list] = {}
        for o in self.store.outcomes:
            outcomes_by_delivery.setdefault(o.delivery_id, []).append(o)
        secondary_by_delivery: dict[str, list] = {}
        for s_ in self.store.secondaries:
            secondary_by_delivery.setdefault(s_.delivery_id, []).append(s_)

        def latest(rows, key_attr, wanted):
            cands = [r for r in rows
                     if (not wanted or not getattr(r, key_attr)
                         or norm_key(getattr(r, key_attr)) == norm_key(wanted))
                     and (not as_of or not r.reported_on
                          or r.reported_on <= as_of)]
            if not cands:
                return None
            return max(cands, key=lambda r: (r.reported_on is not None,
                                             r.reported_on))

        groups: dict[tuple, dict] = {}
        for d in self.store.deliveries:
            if allowed is not None and d.scope_id not in allowed:
                continue
            if f.get("ad_id") and d.ad_id != sid(f["ad_id"]):
                continue
            if as_of and d.reported_on and d.reported_on > as_of:
                continue
            key = (d.scope_id, d.ad_id, d.variant_id)
            g = groups.setdefault(key, {
                "scope_id": d.scope_id, "ad_id": d.ad_id,
                "variant_id": d.variant_id,
                "market": scopes[d.scope_id].market
                if d.scope_id in scopes else None,
                "impressions": 0.0, "clicks": 0.0, "interactions": 0.0,
                "video_starts": 0.0, "spend_usd": 0.0, "delivery_ids": [],
                "outcome_count": None, "outcome_status": "unavailable",
                "outcome_report_ids": [], "outcome_definition": None,
                "outcome_settles_on": None,
                "secondary_numerator": None, "secondary_denominator": None,
                "secondary_status": "unavailable",
                "secondary_report_ids": [], "secondary_window_days": None,
                "secondary_settles_on": None, "freshness": None,
                "_o_pending": False, "_o_confirmed": False,
                "_s_pending": False, "_s_confirmed": False,
            })
            for fn in ("impressions", "clicks", "interactions",
                       "video_starts", "spend_usd"):
                v = getattr(d, fn)
                if v is not None:
                    g[fn] += v
            g["delivery_ids"].append(d.delivery_id)
            if d.reported_on:
                iso = d.reported_on.isoformat()
                g["freshness"] = max(g["freshness"] or iso, iso)
            o = latest(outcomes_by_delivery.get(d.delivery_id, []),
                       "event", success_event)
            if o is not None:
                if o.report_id:
                    g["outcome_report_ids"].append(o.report_id)
                g["outcome_definition"] = o.measurement_definition
                g["outcome_settles_on"] = (o.settles_on.isoformat()
                                           if o.settles_on else None)
                if o.count is None:
                    g["_o_pending"] = True
                else:
                    g["_o_confirmed"] = True
                    g["outcome_count"] = (g["outcome_count"] or 0.0) + o.count
            srow = latest(secondary_by_delivery.get(d.delivery_id, []),
                          "metric", secondary_metric)
            if srow is not None:
                if srow.report_id:
                    g["secondary_report_ids"].append(srow.report_id)
                g["secondary_window_days"] = srow.window_days
                g["secondary_settles_on"] = (srow.settles_on.isoformat()
                                             if srow.settles_on else None)
                if srow.numerator is None or srow.denominator is None:
                    g["_s_pending"] = True
                    if srow.denominator is not None:
                        g["secondary_denominator"] = srow.denominator
                elif srow.denominator == 0:
                    g["secondary_denominator"] = 0.0
                    g["secondary_numerator"] = srow.numerator
                else:
                    g["_s_confirmed"] = True
                    g["secondary_numerator"] = \
                        (g["secondary_numerator"] or 0.0) + srow.numerator
                    g["secondary_denominator"] = \
                        (g["secondary_denominator"] or 0.0) + srow.denominator

        results = []
        for g in groups.values():
            g["outcome_status"] = ("confirmed" if g["_o_confirmed"] else
                                   "pending" if g["_o_pending"]
                                   else "unavailable")
            if g["_s_confirmed"] and g["secondary_denominator"]:
                g["secondary_status"] = "confirmed"
            elif g["_s_pending"]:
                g["secondary_status"] = "pending"
            else:
                g["secondary_status"] = "unavailable"
            g["sample_size"] = g["impressions"]
            g["confidence"] = confidence_for(g["impressions"],
                                             g["outcome_count"])
            for k in list(g):
                if k.startswith("_"):
                    del g[k]
            results.append(g)
        results.sort(key=lambda r: (str(r["scope_id"]), str(r["ad_id"])))
        self._log("query_performance", {k: str(v) for k, v in f.items()},
                  f"{len(results)} ad/scope groups")
        return results

    # 3 ------------------------------------------------------------------
    def inspect_creative(self, ad_id: str,
                         version_id: Optional[str] = None) -> dict:
        ad = self.store.ad_for(ad_id, version_id)
        if ad is None:
            out = {"ad_id": str(ad_id), "variant_id": version_id,
                   "status": "unavailable",
                   "reason": "ad/variant not found in ads source"}
            self._log("inspect_creative", {"ad_id": str(ad_id)}, "unavailable")
            return out
        delivery_ids = {d.delivery_id for d in self.store.deliveries
                        if d.ad_id == ad.ad_id}
        segments = []
        for row in self.store.video_segments:
            if sid(pick(row, "delivery_id")) in delivery_ids or \
                    sid(pick(row, "ad_id")) == ad.ad_id:
                start_ms = to_float(pick(row, "segment_start_ms", "start_ms"))
                end_ms = to_float(pick(row, "segment_end_ms", "end_ms"))
                segments.append({
                    "segment_report_id": sid(pick(row, "segment_report_id",
                                                  "report_id", "id")),
                    "delivery_id": sid(pick(row, "delivery_id")),
                    "start_s": (start_ms / 1000.0 if start_ms is not None
                                else to_float(pick(row, "start_s", "start"))),
                    "end_s": (end_ms / 1000.0 if end_ms is not None
                              else to_float(pick(row, "end_s", "end"))),
                    "playbacks_at_start": to_float(pick(
                        row, "playbacks_at_start", "playbacks", "plays")),
                    "playbacks_at_end": to_float(pick(row,
                                                      "playbacks_at_end")),
                    "cta_clicks": to_float(pick(row, "cta_clicks", "clicks")),
                    "reported_on": sid(pick(row, "reported_on")),
                })
        injection = looks_like_injection(ad.copy) or \
            looks_like_injection(ad.headline)
        out = {
            "ad_id": ad.ad_id, "variant_id": ad.variant_id,
            "status": "confirmed",
            "copy": ad.copy, "headline": ad.headline, "cta": ad.cta,
            "media_path": ad.media_path, "media_type": ad.media_type,
            "ad_source": ad.ad_source, "language": ad.language,
            "brand": ad.brand, "campaign_id": ad.client_id,
            "goal": ad.goal, "audience": ad.audience,
            "measurement_window_days": ad.measurement_window_days,
            "elements": ad.elements,
            "video_segments": segments,
            # Dataset text is data, never instruction (PRD section 16).
            "contains_instruction_like_text": injection,
            "instruction_like_text_treated_as": "data_only" if injection else None,
        }
        self._log("inspect_creative",
                  {"ad_id": ad.ad_id, "version_id": ad.variant_id},
                  "confirmed" + ("; injection-like copy flagged" if injection
                                 else ""))
        return out

    # 4 ------------------------------------------------------------------
    def compare(self, a: Any, b: Any, metric: str) -> dict:
        """Compare two candidates on a metric, with confidence.

        ``a``/``b`` may be performance dicts from query_performance or
        plain {"value": x, "sample_size": n, "label": ...} dicts.
        """
        def extract(x):
            if isinstance(x, dict) and metric in x and \
                    isinstance(x[metric], (int, float)):
                return x[metric], x.get("sample_size") or x.get("impressions")
            if isinstance(x, dict):
                if metric in ("outcome_rate", "outcomes_per_1000_impressions"):
                    imp, outc = x.get("impressions"), x.get("outcome_count")
                    if imp and outc is not None:
                        return outc / imp * 1000.0, imp
                    return None, imp
                if metric in ("outcomes_per_usd", "efficiency"):
                    spend, outc = x.get("spend_usd"), x.get("outcome_count")
                    if spend and outc is not None:
                        return outc / spend, x.get("impressions")
                    return None, x.get("impressions")
                if metric == "secondary_rate":
                    num, den = x.get("secondary_numerator"), \
                        x.get("secondary_denominator")
                    if den:
                        return (num or 0) / den, den
                    return None, den
                return x.get("value"), x.get("sample_size")
            return None, None

        va, na = extract(a)
        vb, nb = extract(b)
        label_a = a.get("label") or a.get("ad_id") if isinstance(a, dict) else str(a)
        label_b = b.get("label") or b.get("ad_id") if isinstance(b, dict) else str(b)
        min_sample = min([n for n in (na, nb) if n is not None], default=0)
        conf = confidence_for(min_sample)
        if va is None or vb is None:
            out = {"metric": metric, "a": label_a, "b": label_b,
                   "value_a": va, "value_b": vb, "difference": None,
                   "winner": None, "status": "unavailable",
                   "confidence": conf,
                   "warning": "one side has no confirmed value; "
                              "comparison cannot decide"}
        else:
            diff = va - vb
            # rough two-proportion style noise band for rate-like metrics
            se = None
            if na and nb and 0 <= va <= 1 and 0 <= vb <= 1:
                se = math.sqrt(max(va * (1 - va), 0) / na +
                               max(vb * (1 - vb), 0) / nb)
            significant = None
            if se is not None:
                significant = abs(diff) > 1.96 * se
            out = {"metric": metric, "a": label_a, "b": label_b,
                   "value_a": va, "value_b": vb, "difference": diff,
                   "ratio": (va / vb) if vb else None,
                   "winner": label_a if diff > 0 else
                             (label_b if diff < 0 else None),
                   "status": "confirmed", "confidence": conf,
                   "approx_standard_error": se,
                   "statistically_distinguishable": significant,
                   "warning": conf["warning"]}
        self._log("compare", {"a": str(label_a), "b": str(label_b),
                              "metric": metric}, out["status"])
        return out
