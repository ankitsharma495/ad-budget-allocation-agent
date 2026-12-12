"""Schema-flexible adapters for the supplied dataset (PRD section 14).

Design rules:
- Introspect SQLite tables/columns; never assume one exact schema.
- Alias-map likely column names onto a small canonical vocabulary.
- Missing optional files/tables yield empty collections plus an explicit
  entry in ``DataStore.unavailable_sources`` -- never invented numbers.
- Join chain: case_id -> case_scopes, scope_id -> delivery_report,
  delivery_id -> outcome_reports / secondary_reports, ad_id -> ads.
"""
from __future__ import annotations

import csv
import json
import re
import sqlite3
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterable, Optional

# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------

def norm_key(k: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(k).strip().lower()).strip("_")


def norm_row(row: dict) -> dict:
    return {norm_key(k): v for k, v in row.items()}


def pick(row: dict, *names: str, default=None):
    """First present, non-empty value among alias names (normalised keys)."""
    for n in names:
        v = row.get(norm_key(n))
        if v is not None and v != "":
            return v
    return default


def to_float(v, default=None):
    if v is None or v == "":
        return default
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(",", "").replace("$", "").replace("%", "")
    try:
        return float(s)
    except ValueError:
        return default


def to_bool(v, default=None):
    if v is None or v == "":
        return default
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(v)
    s = str(v).strip().lower()
    if s in {"1", "true", "yes", "y", "eligible", "t"}:
        return True
    if s in {"0", "false", "no", "n", "ineligible", "f"}:
        return False
    return default


def parse_date(v) -> Optional[date]:
    if v is None or v == "":
        return None
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v).strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y", "%Y-%m-%dT%H:%M:%S",
                "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%SZ"):
        try:
            return datetime.strptime(s[:19], fmt).date()
        except ValueError:
            continue
    m = re.search(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        try:
            return date.fromisoformat(m.group(1))
        except ValueError:
            return None
    return None


def sid(v) -> Optional[str]:
    if v is None or v == "":
        return None
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


# --------------------------------------------------------------------------
# canonical records
# --------------------------------------------------------------------------

@dataclass
class Request:
    case_id: str
    client_id: Optional[str] = None      # campaign/client identifier
    budget_usd: float = 0.0
    objective: Optional[str] = None
    success_event: Optional[str] = None
    measurement_definition: Optional[str] = None
    secondary_metric: Optional[str] = None
    secondary_operator: Optional[str] = None
    secondary_limit: Optional[float] = None
    as_of: Optional[date] = None
    deadline: Optional[date] = None
    text: str = ""
    outcome_value_usd: Optional[float] = None
    incentive_cost_usd: Optional[float] = None
    raw: dict = field(default_factory=dict)


@dataclass
class Brief:
    client_id: str
    goal: Optional[str] = None
    audience: Optional[str] = None
    qualifying_outcome: Optional[str] = None
    budget_usd: Optional[float] = None
    testing_allowance_usd: Optional[float] = None
    deadline: Optional[date] = None
    markets: list = field(default_factory=list)
    raw: dict = field(default_factory=dict)


@dataclass
class Scope:
    scope_id: str
    case_id: Optional[str] = None
    client_id: Optional[str] = None
    country: Optional[str] = None
    region: Optional[str] = None
    audience: Optional[str] = None
    audience_language: Optional[str] = None
    platform: Optional[str] = None
    placement: Optional[str] = None
    eligible: Optional[bool] = None
    max_spend_usd: Optional[float] = None
    channel: Optional[str] = None
    device: Optional[str] = None
    os: Optional[str] = None
    age_band: Optional[str] = None
    raw: dict = field(default_factory=dict)

    @property
    def market(self) -> str:
        return self.country or self.region or self.platform or "unknown_market"


@dataclass
class Ad:
    ad_id: str
    variant_id: Optional[str] = None
    client_id: Optional[str] = None
    copy: Optional[str] = None
    headline: Optional[str] = None
    cta: Optional[str] = None
    media_path: Optional[str] = None
    media_type: Optional[str] = None
    ad_source: Optional[str] = None       # campaign | peer
    language: Optional[str] = None
    goal: Optional[str] = None
    audience: Optional[str] = None
    measurement_window_days: Optional[float] = None
    elements: dict = field(default_factory=dict)
    brand: Optional[str] = None
    raw: dict = field(default_factory=dict)


@dataclass
class Delivery:
    delivery_id: str
    scope_id: Optional[str] = None
    ad_id: Optional[str] = None
    variant_id: Optional[str] = None
    impressions: Optional[float] = None
    clicks: Optional[float] = None
    interactions: Optional[float] = None
    video_starts: Optional[float] = None
    spend_usd: Optional[float] = None
    reported_on: Optional[date] = None
    raw: dict = field(default_factory=dict)


@dataclass
class Outcome:
    delivery_id: str
    report_id: Optional[str] = None
    stage: Optional[str] = None
    event: Optional[str] = None
    count: Optional[float] = None          # None + settles_on = pending
    reported_on: Optional[date] = None
    settles_on: Optional[date] = None
    measurement_definition: Optional[str] = None
    window_days: Optional[float] = None
    raw: dict = field(default_factory=dict)


@dataclass
class Secondary:
    delivery_id: str
    report_id: Optional[str] = None
    metric: Optional[str] = None
    numerator: Optional[float] = None
    denominator: Optional[float] = None
    window_days: Optional[float] = None
    reported_on: Optional[date] = None
    settles_on: Optional[date] = None
    raw: dict = field(default_factory=dict)


@dataclass
class AdLimit:
    ad_id: Optional[str]
    variant_id: Optional[str]
    max_spend_usd: Optional[float]
    effective_on: Optional[date]
    scope_id: Optional[str] = None
    limit_id: Optional[str] = None
    remaining_capacity: Optional[float] = None
    reported_on: Optional[date] = None
    reason: Optional[str] = None
    raw: dict = field(default_factory=dict)


# --------------------------------------------------------------------------
# low-level readers
# --------------------------------------------------------------------------

def read_csv_rows(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return [norm_row(r) for r in csv.DictReader(fh)]


def read_sqlite_tables(path: Path) -> dict[str, list[dict]]:
    """Return {table_name: [normalised rows]} for every user table/view."""
    out: dict[str, list[dict]] = {}
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        con.row_factory = sqlite3.Row
        names = [r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type IN ('table','view') "
            "AND name NOT LIKE 'sqlite_%'")]
        for name in names:
            try:
                rows = con.execute(f'SELECT * FROM "{name}"').fetchall()
            except sqlite3.Error:
                continue
            out[name] = [norm_row(dict(r)) for r in rows]
    finally:
        con.close()
    return out


def choose_table(tables: dict[str, list[dict]], hints: Iterable[str]) -> list[dict]:
    """Pick the table whose name best matches hints, else the largest."""
    if not tables:
        return []
    hints = [norm_key(h) for h in hints]
    best, best_score = None, -1
    for name, rows in tables.items():
        n = norm_key(name)
        score = sum(2 for h in hints if h and h in n)
        if score > best_score or (score == best_score and best is not None
                                   and len(rows) > len(tables[best])):
            best, best_score = name, score
    return tables[best] if best else []


def find_file(data_dir: Path, *candidate_names: str) -> Optional[Path]:
    """Exact name first, then case-insensitive / substring match."""
    for name in candidate_names:
        p = data_dir / name
        if p.exists():
            return p
    if not data_dir.exists():
        return None
    wanted = [norm_key(Path(c).stem) for c in candidate_names]
    for p in sorted(data_dir.iterdir()):
        if p.is_file() and norm_key(p.stem) in wanted:
            return p
    for p in sorted(data_dir.iterdir()):
        if p.is_file() and any(w in norm_key(p.stem) for w in wanted):
            return p
    return None


# --------------------------------------------------------------------------
# DataStore
# --------------------------------------------------------------------------

class DataStore:
    """Loads whatever of the PRD section-14 sources exist in ``data_dir``."""

    SQLITE_SOURCES = {
        "scopes": ("case_scopes.sqlite", ["scope"]),
        "ads": ("ads.sqlite", ["ad"]),
        "deliveries": ("delivery_report.sqlite", ["delivery"]),
        "outcomes": ("outcome_reports.sqlite", ["outcome"]),
        "secondaries": ("secondary_reports.sqlite", ["secondary"]),
        "ad_limits": ("ad_limits.sqlite", ["limit"]),
        "ab_tests": ("ab_tests.sqlite", ["ab", "test", "experiment"]),
        "video_segments": ("video_segment_metrics.sqlite", ["video", "segment"]),
    }

    def __init__(self, data_dir: str | Path):
        self.data_dir = Path(data_dir)
        self.unavailable_sources: list[str] = []
        self.schema_report: dict[str, Any] = {}
        self.requests: list[Request] = []
        self.briefs: dict[str, Brief] = {}
        self.scopes: list[Scope] = []
        self.ads: list[Ad] = []
        self.deliveries: list[Delivery] = []
        self.outcomes: list[Outcome] = []
        self.secondaries: list[Secondary] = []
        self.ad_limits: list[AdLimit] = []
        self.ab_tests: list[dict] = []
        self.video_segments: list[dict] = []
        self._load()

    # -- loading -----------------------------------------------------------
    def _load(self):
        self._load_requests()
        self._load_briefs()
        raw: dict[str, list[dict]] = {}
        for key, (fname, hints) in self.SQLITE_SOURCES.items():
            path = find_file(self.data_dir, fname)
            if path is None:
                self.unavailable_sources.append(fname)
                raw[key] = []
                continue
            try:
                tables = read_sqlite_tables(path)
            except sqlite3.Error as exc:
                self.unavailable_sources.append(f"{fname} (unreadable: {exc})")
                raw[key] = []
                continue
            rows = choose_table(tables, hints)
            raw[key] = rows
            self.schema_report[fname] = {
                "tables": {t: (sorted(r[0].keys()) if r else [])
                           for t, r in tables.items()},
                "rows_used": len(rows),
            }
        self.scopes = [self._scope(r) for r in raw["scopes"]]
        self.ads = [self._ad(r) for r in raw["ads"]]
        self.deliveries = [self._delivery(r) for r in raw["deliveries"]]
        self.outcomes = [self._outcome(r) for r in raw["outcomes"]]
        self.secondaries = [self._secondary(r) for r in raw["secondaries"]]
        self.ad_limits = [self._ad_limit(r) for r in raw["ad_limits"]]
        self.ab_tests = raw["ab_tests"]
        self.video_segments = raw["video_segments"]

    def _load_requests(self):
        path = find_file(self.data_dir, "marketing_requests.csv", "requests.csv")
        if path is None:
            self.unavailable_sources.append("marketing_requests.csv")
            return
        for r in read_csv_rows(path):
            case_id = sid(pick(r, "case_id", "request_id", "id"))
            if case_id is None:
                continue
            # secondary limit may be expressed as a percent ("8%")
            limit_raw = pick(r, "secondary_limit_pct", "secondary_limit",
                             "secondary_metric_limit", "guardrail_limit",
                             "limit")
            limit = to_float(limit_raw)
            # secondary_limit_pct / sample limits are already in percent
            # units (e.g. 10 means 10%); keep them as-is.
            text = " ".join(str(pick(r, k, default="") or "") for k in (
                "question", "request_text", "request", "prompt",
                "description", "notes", "objective_text", "instructions")).strip()
            self.requests.append(Request(
                case_id=case_id,
                client_id=sid(pick(r, "client_id", "campaign_id", "campaign",
                                   "client", "brand_id")),
                budget_usd=to_float(pick(r, "budget_usd", "budget",
                                         "total_budget_usd", "budget_amount"), 0.0),
                objective=sid(pick(r, "objective", "goal", "goal_metric")),
                success_event=sid(pick(r, "success_event", "primary_metric",
                                       "goal_metric", "qualifying_outcome",
                                       "outcome_event", "event")),
                measurement_definition=sid(pick(
                    r, "measurement_definition", "measurement", "attribution")),
                secondary_metric=sid(pick(r, "secondary_metric",
                                          "guardrail_metric", "guardrail",
                                          "secondary")),
                secondary_operator=sid(pick(r, "secondary_operator",
                                            "operator", "guardrail_operator")),
                secondary_limit=limit,
                as_of=parse_date(pick(r, "as_of", "asof", "date", "request_date")),
                deadline=parse_date(pick(r, "decision_deadline", "deadline",
                                         "due_date", "result_deadline")),
                outcome_value_usd=to_float(pick(r, "outcome_value_usd",
                                                "outcome_value")),
                incentive_cost_usd=to_float(pick(r, "incentive_cost_usd",
                                                 "incentive_cost")),
                text=text,
                raw=r,
            ))

    def _load_briefs(self):
        folder = None
        for name in ("campaign_briefs", "briefs", "campaign-briefs"):
            if (self.data_dir / name).is_dir():
                folder = self.data_dir / name
                break
        if folder is None:
            self.unavailable_sources.append("campaign_briefs/")
            return
        for path in sorted(folder.iterdir()):
            if not path.is_file():
                continue
            data: dict[str, Any] = {}
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if path.suffix.lower() == ".json":
                try:
                    parsed = json.loads(text)
                    if isinstance(parsed, dict):
                        data = norm_row(parsed)
                except json.JSONDecodeError:
                    data = {}
            if not data:
                # key: value / key = value lines (md/txt/csv-ish briefs)
                for line in text.splitlines():
                    m = re.match(r"\s*[-*# ]*([A-Za-z][\w /-]{1,40})\s*[:=]\s*(.+)",
                                 line)
                    if m:
                        data.setdefault(norm_key(m.group(1)), m.group(2).strip())
                data.setdefault("_text", text)
            client_id = sid(pick(data, "client_id", "campaign_id", "campaign",
                                 "client", "id"))
            if not client_id and data.get("_text"):
                m = re.search(r"Campaign ID\D*(campaign_[A-Za-z0-9_-]+)", data["_text"])
                client_id = m.group(1) if m else None
            client_id = client_id or path.stem
            if data.get("_text"):
                for label, key in (("Total budget", "budget"),
                                   ("Testing allowance", "testing_allowance")):
                    m = re.search(label + r"[^0-9$]*\$?\s*([\d,]+(?:\.\d+)?)",
                                  data["_text"], re.I)
                    if m:
                        data.setdefault(key, m.group(1))
            allowance = to_float(pick(data, "testing_allowance_usd",
                                      "testing_allowance", "test_allowance",
                                      "test_budget_usd", "testing_budget"))
            if allowance is None and data.get("_text"):
                m = re.search(r"testing allowance[^0-9$]*\$?\s*([\d,]+(?:\.\d+)?)",
                              data["_text"], re.I)
                if m:
                    allowance = to_float(m.group(1))
            markets_raw = pick(data, "markets", "market", "countries", "country")
            markets = ([s.strip() for s in re.split(r"[,;/]", str(markets_raw))
                        if s.strip()] if markets_raw else [])
            self.briefs[str(client_id)] = Brief(
                client_id=str(client_id),
                goal=sid(pick(data, "goal", "objective", "goal_metric")),
                audience=sid(pick(data, "audience", "target_audience")),
                qualifying_outcome=sid(pick(data, "qualifying_outcome",
                                            "success_event", "outcome")),
                budget_usd=to_float(pick(data, "budget_usd", "budget")),
                testing_allowance_usd=allowance,
                deadline=parse_date(pick(data, "deadline")),
                markets=markets,
                raw=data,
            )

    # -- row -> canonical --------------------------------------------------
    @staticmethod
    def _scope(r: dict) -> Scope:
        return Scope(
            scope_id=sid(pick(r, "scope_id", "id")) or "",
            case_id=sid(pick(r, "case_id", "request_id")),
            client_id=sid(pick(r, "client_id", "campaign_id", "campaign")),
            country=sid(pick(r, "country", "market", "geo")),
            region=sid(pick(r, "region")),
            audience=sid(pick(r, "audience", "audience_segment", "segment")),
            audience_language=sid(pick(r, "audience_language", "language",
                                       "locale", "audience_locale")),
            platform=sid(pick(r, "platform", "channel")),
            placement=sid(pick(r, "placement")),
            eligible=to_bool(pick(r, "eligible", "is_eligible", "eligibility")),
            channel=sid(pick(r, "channel")),
            device=sid(pick(r, "device")),
            os=sid(pick(r, "os")),
            age_band=sid(pick(r, "age_band", "age")),
            max_spend_usd=to_float(pick(r, "max_spend_usd", "max_spend",
                                        "scope_cap_usd", "cap_usd", "cap")),
            raw=r)

    @staticmethod
    def _ad(r: dict) -> Ad:
        elements = {}
        for key in ("headline", "image", "video", "cta", "copy", "hook",
                    "offer", "landing_page", "format"):
            v = pick(r, key, f"{key}_id", f"{key}_detail")
            if v is not None:
                elements[key] = v
        return Ad(
            ad_id=sid(pick(r, "ad_id", "id")) or "",
            variant_id=sid(pick(r, "variant_id", "version_id", "ad_variant_id",
                                "variant", "version")),
            client_id=sid(pick(r, "client_id", "campaign_id", "campaign")),
            copy=sid(pick(r, "copy", "ad_copy", "body", "text", "primary_text")),
            headline=sid(pick(r, "headline", "title")),
            cta=sid(pick(r, "cta", "call_to_action")),
            media_path=sid(pick(r, "media_path", "media", "image_path",
                                "video_path", "asset_path")),
            media_type=sid(pick(r, "media_type", "format", "creative_type")),
            ad_source=(sid(pick(r, "ad_source", "source")) or "").lower() or None,
            language=sid(pick(r, "language", "copy_language", "locale")),
            goal=sid(pick(r, "goal", "objective", "success_event")),
            audience=sid(pick(r, "audience", "target_audience")),
            measurement_window_days=to_float(pick(
                r, "measurement_window_days", "window_days", "window")),
            elements=elements, brand=sid(pick(r, 'brand')), raw=r)

    @staticmethod
    def _delivery(r: dict) -> Delivery:
        return Delivery(
            delivery_id=sid(pick(r, "delivery_id", "id")) or "",
            scope_id=sid(pick(r, "scope_id")),
            ad_id=sid(pick(r, "ad_id")),
            variant_id=sid(pick(r, "variant_id", "version_id",
                                "ad_variant_id", "variant")),
            impressions=to_float(pick(r, "impressions", "impr", "views")),
            clicks=to_float(pick(r, "clicks", "link_clicks")),
            interactions=to_float(pick(r, "interactions", "engagements")),
            video_starts=to_float(pick(r, "video_starts", "video_views",
                                       "starts")),
            spend_usd=to_float(pick(r, "spend_usd", "spend", "cost_usd", "cost",
                                    "amount_spent_usd")),
            reported_on=parse_date(pick(r, "reported_on", "date",
                                        "delivery_date", "as_of")),
            raw=r)

    @staticmethod
    def _outcome(r: dict) -> Outcome:
        # A funnel table may carry several count columns; prefer explicit
        # count/value, else the first recognised outcome-ish column.
        count = to_float(pick(r, "count", "value", "outcome_count",
                              "success_count", "conversions", "orders",
                              "fulfilled_orders", "downloads", "signups",
                              "purchases", "leads", "qualified_leads"))
        return Outcome(
            delivery_id=sid(pick(r, "delivery_id")) or "",
            report_id=sid(pick(r, "report_id", "id")),
            stage=sid(pick(r, "stage")),
            event=sid(pick(r, "event", "success_event", "outcome_event",
                           "metric", "event_name")),
            count=count,
            reported_on=parse_date(pick(r, "reported_on", "date", "as_of")),
            settles_on=parse_date(pick(r, "settles_on", "settlement_date",
                                       "final_on", "available_on")),
            measurement_definition=sid(pick(r, "measurement_definition",
                                            "measurement", "definition")),
            window_days=to_float(pick(r, "window_days", "window")),
            raw=r)

    @staticmethod
    def _secondary(r: dict) -> Secondary:
        return Secondary(
            delivery_id=sid(pick(r, "delivery_id")) or "",
            report_id=sid(pick(r, "report_id", "id")),
            metric=sid(pick(r, "metric", "secondary_metric", "name")),
            numerator=to_float(pick(r, "numerator", "num", "value_num",
                                    "returns", "secondary_numerator")),
            denominator=to_float(pick(r, "denominator", "den", "value_den",
                                      "orders", "secondary_denominator")),
            window_days=to_float(pick(r, "window_days", "window")),
            reported_on=parse_date(pick(r, "reported_on", "date", "as_of")),
            settles_on=parse_date(pick(r, "settles_on", "settlement_date",
                                       "final_on", "available_on")),
            raw=r)

    @staticmethod
    def _ad_limit(r: dict) -> AdLimit:
        return AdLimit(
            ad_id=sid(pick(r, "ad_id")),
            variant_id=sid(pick(r, "variant_id", "version_id",
                                "ad_variant_id", "variant")),
            max_spend_usd=to_float(pick(r, "max_spend_usd", "max_spend",
                                        "remaining_capacity_usd",
                                        "remaining_capacity", "cap_usd", "cap")),
            effective_on=parse_date(pick(r, "effective_on", "effective_date",
                                         "from_date", "date")),
            scope_id=sid(pick(r, "scope_id")),
            limit_id=sid(pick(r, "limit_id", "id")),
            remaining_capacity=to_float(pick(r, "remaining_capacity",
                                             "capacity")),
            reported_on=parse_date(pick(r, "reported_on")),
            reason=sid(pick(r, "reason", "note", "notes")),
            raw=r)

    # -- lookups -----------------------------------------------------------
    def brief_for(self, request: Request) -> Optional[Brief]:
        if request.client_id and request.client_id in self.briefs:
            return self.briefs[request.client_id]
        # fall back: a brief whose qualifying outcome matches the request
        for b in self.briefs.values():
            if b.qualifying_outcome and request.success_event and \
                    norm_key(b.qualifying_outcome) == norm_key(request.success_event):
                return b
        return None

    def scopes_for(self, request: Request) -> list[Scope]:
        exact = [s for s in self.scopes if s.case_id == request.case_id]
        if exact:
            return exact
        if request.client_id:
            return [s for s in self.scopes
                    if s.client_id == request.client_id and not s.case_id]
        return []

    def ad_for(self, ad_id, variant_id=None) -> Optional[Ad]:
        cands = [a for a in self.ads if a.ad_id == sid(ad_id)]
        if not cands:
            # variant id may be the primary key in ads.sqlite
            cands = [a for a in self.ads
                     if a.variant_id == sid(variant_id or ad_id)]
        if variant_id:
            exact = [a for a in cands if a.variant_id == sid(variant_id)]
            if exact:
                return exact[0]
        return cands[0] if cands else None

    def current_ad_limit(self, ad_id, variant_id, as_of, scope_id=None):
        """Latest limit in effect and reported by as_of for this placement.

        A limit whose effective_on or reported_on is after as_of is future
        evidence and must not change today's plan. Scope-specific limits
        (real dataset) only apply to their scope.
        """
        applicable = []
        for lim in self.ad_limits:
            if lim.max_spend_usd is None:
                continue
            if lim.scope_id and scope_id and lim.scope_id != sid(scope_id):
                continue
            if lim.ad_id and sid(ad_id) and lim.ad_id != sid(ad_id):
                continue
            if lim.variant_id and variant_id and \
                    lim.variant_id != sid(variant_id):
                continue
            if not lim.ad_id and not lim.variant_id:
                continue
            if as_of and lim.effective_on and lim.effective_on > as_of:
                continue
            if as_of and lim.reported_on and lim.reported_on > as_of:
                continue
            applicable.append(lim)
        if not applicable:
            return None
        # scope-specific beats generic; then latest effective, then reported
        applicable.sort(key=lambda l: (
            1 if (scope_id and l.scope_id == sid(scope_id)) else 0,
            l.effective_on or date.min, l.reported_on or date.min))
        return applicable[-1]

    def ad_limit_for(self, ad_id, variant_id, as_of, scope_id=None):
        lim = self.current_ad_limit(ad_id, variant_id, as_of, scope_id)
        return lim.max_spend_usd if lim else None
