"""Provider-agnostic LLM client (stdlib only, no keys in code).

Supports OpenAI-compatible chat APIs (OpenAI, Groq, OpenRouter, or any
custom ``base_url``) and the Anthropic Messages API. Features:

- structured JSON responses validated against a small JSON-schema subset,
  with retry-on-invalid (the validation error is fed back to the model);
- per-call usage / token / cost accounting;
- a response cache keyed by prompt hash (``.llm_cache/`` by default --
  excluded from code.zip and GitHub; only a summary is shipped);
- timeouts and exponential backoff on HTTP 429 / 5xx;
- a clear :class:`LLMConfigError` when no API key is configured.

Configuration is environment-only (see README "LLM layer")::

    LLM_PROVIDER   openai | groq | openrouter | anthropic | custom
    LLM_MODEL      model name (provider default if unset)
    LLM_API_KEY    generic key; or OPENAI_API_KEY / GROQ_API_KEY /
                   OPENROUTER_API_KEY / ANTHROPIC_API_KEY
    LLM_BASE_URL   override API base URL
    LLM_INPUT_COST_PER_1M / LLM_OUTPUT_COST_PER_1M   pricing for the
                   usage report (USD per 1M tokens; 0 = not configured)
    LLM_CACHE_DIR, LLM_TIMEOUT_S, LLM_MAX_TOKENS, LLM_TEMPERATURE

The transport is injectable so tests mock the network completely; no
test (and no default run) ever calls a real API.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

PROVIDERS = {
    # provider: (default base_url, default model, key env var, kind)
    "openai": ("https://api.openai.com/v1", "gpt-4o-mini",
               "OPENAI_API_KEY", "openai"),
    "groq": ("https://api.groq.com/openai/v1", "openai/gpt-oss-120b",
             "GROQ_API_KEY", "openai"),
    "openrouter": ("https://openrouter.ai/api/v1", "openrouter/free",
                   "OPENROUTER_API_KEY", "openai"),
    "anthropic": ("https://api.anthropic.com", "claude-3-5-haiku-latest",
                  "ANTHROPIC_API_KEY", "anthropic"),
    "custom": ("", "", "LLM_API_KEY", "openai"),
}


# Known list pricing (USD per 1M tokens) used only when the operator has
# not configured LLM_INPUT_COST_PER_1M / LLM_OUTPUT_COST_PER_1M. Pricing
# stays fully configurable; unknown models report cost as not configured
# rather than guessed. Groq openai/gpt-oss-120b: $0.15 in / $0.60 out
# (Groq production-model docs, Nov 2026).
KNOWN_PRICING = {("groq", "openai/gpt-oss-120b"): (0.15, 0.60)}

# Groq sits behind Cloudflare, which rejects urllib's default User-Agent
# with 403 error 1010. Send an explicit SDK-style UA for every provider.
USER_AGENT = "groq-python/0.37.1 (ad-budget-allocation-agent)"


class LLMError(Exception):
    """Any LLM transport / response failure (caller falls back)."""


class LLMConfigError(LLMError):
    """Missing/invalid configuration -- raised before any output is written."""


@dataclass
class LLMConfig:
    provider: str = "openai"
    model: str = ""
    api_key: str = ""
    base_url: str = ""
    kind: str = "openai"            # "openai" (chat/completions) | "anthropic"
    timeout_s: float = 60.0
    max_tokens: int = 16000  # batched calls need headroom; cap, not billed
    temperature: float = 0.2
    max_retries: int = 3            # transport retries (429 / 5xx / timeout)
    schema_retries: int = 2         # re-ask when JSON/schema is invalid
    cache_dir: Optional[str] = ".llm_cache"
    input_cost_per_1m: float = 0.0
    output_cost_per_1m: float = 0.0
    json_mode: bool = True          # response_format=json_object (OpenAI-kind)
    extra_headers: dict = field(default_factory=dict)
    requests_per_minute: float = 0.0   # pacing; OpenRouter free = 20/min
    # ^ e.g. a local wrapper may inject surrogate/proxy auth headers here,
    #   or supply a custom transport that rewrites Authorization. The
    #   submission code itself only ever reads keys from the environment.

    @classmethod
    def from_env(cls, env: Optional[dict] = None) -> "LLMConfig":
        env = os.environ if env is None else env
        provider = (env.get("LLM_PROVIDER") or "openai").strip().lower()
        if provider not in PROVIDERS:
            raise LLMConfigError(
                f"unknown LLM_PROVIDER {provider!r}; expected one of "
                f"{sorted(PROVIDERS)}")
        base_default, model_default, key_env, kind = PROVIDERS[provider]
        api_key = env.get("LLM_API_KEY") or env.get(key_env) or ""
        if not api_key:
            raise LLMConfigError(
                f"no API key for LLM provider {provider!r}: set LLM_API_KEY "
                f"or {key_env} in the environment (never in code or chat). "
                "Run without --llm for the deterministic-only agent.")
        base_url = (env.get("LLM_BASE_URL") or base_default).rstrip("/")
        if not base_url:
            raise LLMConfigError(
                "LLM_BASE_URL is required for LLM_PROVIDER=custom "
                "(OpenAI-compatible base URL, e.g. https://host/v1)")
        model = env.get("LLM_MODEL") or model_default
        if not model:
            raise LLMConfigError(
                "LLM_MODEL is required for LLM_PROVIDER=custom")

        def _f(name, default):
            try:
                return float(env[name]) if env.get(name) else default
            except ValueError:
                raise LLMConfigError(f"{name} must be a number")

        cache = env.get("LLM_CACHE_DIR", ".llm_cache")
        return cls(
            provider=provider, model=model, api_key=api_key,
            base_url=base_url, kind=kind,
            timeout_s=_f("LLM_TIMEOUT_S", 60.0),
            max_tokens=int(_f("LLM_MAX_TOKENS", 16000)),
            temperature=_f("LLM_TEMPERATURE", 0.2),
            cache_dir=cache or None,
            input_cost_per_1m=_f(
                "LLM_INPUT_COST_PER_1M",
                KNOWN_PRICING.get((provider, model), (0.0, 0.0))[0]),
            output_cost_per_1m=_f(
                "LLM_OUTPUT_COST_PER_1M",
                KNOWN_PRICING.get((provider, model), (0.0, 0.0))[1]),
            json_mode=(env.get("LLM_JSON_MODE", "1") not in ("0", "false")),
            requests_per_minute=_f(
                "LLM_REQUESTS_PER_MINUTE",
                20.0 if provider == "openrouter" else 0.0),
        )

    @property
    def pricing_configured(self) -> bool:
        return bool(self.input_cost_per_1m or self.output_cost_per_1m)

    def cost_usd(self, input_tokens: int, output_tokens: int) -> float:
        return round(input_tokens / 1e6 * self.input_cost_per_1m
                     + output_tokens / 1e6 * self.output_cost_per_1m, 6)


@dataclass
class Usage:
    """Billed usage (cache hits are counted separately, not billed)."""
    calls: int = 0                  # logical chat_json calls
    network_calls: int = 0          # actual HTTP requests (incl. retries)
    cache_hits: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    failures: int = 0

    def add(self, other: "Usage") -> None:
        for f in ("calls", "network_calls", "cache_hits", "input_tokens",
                  "output_tokens", "failures"):
            setattr(self, f, getattr(self, f) + getattr(other, f))
        self.cost_usd = round(self.cost_usd + other.cost_usd, 6)

    def as_dict(self) -> dict:
        return {"calls": self.calls, "network_calls": self.network_calls,
                "cache_hits": self.cache_hits,
                "input_tokens": self.input_tokens,
                "output_tokens": self.output_tokens,
                "total_tokens": self.input_tokens + self.output_tokens,
                "cost_usd": self.cost_usd, "failures": self.failures}


# ---------------------------------------------------------------------------
# minimal JSON-schema validation (subset used by our prompts)
# ---------------------------------------------------------------------------

def validate_schema(value: Any, schema: dict, path: str = "$") -> list[str]:
    errors: list[str] = []
    types = schema.get("type")
    if types:
        types = [types] if isinstance(types, str) else types
        ok = any(_type_ok(value, t) for t in types)
        if not ok:
            return [f"{path}: expected type {types}, got "
                    f"{type(value).__name__}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in enum {schema['enum']}")
    if isinstance(value, dict):
        for req in schema.get("required", []):
            if req not in value:
                errors.append(f"{path}: missing required key {req!r}")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value:
                if key not in props:
                    errors.append(f"{path}: unexpected key {key!r}")
        for key, subschema in props.items():
            if key in value:
                errors += validate_schema(value[key], subschema,
                                          f"{path}.{key}")
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: more than {schema['maxItems']} items")
        if "items" in schema:
            for i, item in enumerate(value):
                errors += validate_schema(item, schema["items"],
                                          f"{path}[{i}]")
    if isinstance(value, str) and "minLength" in schema \
            and len(value) < schema["minLength"]:
        errors.append(f"{path}: shorter than {schema['minLength']} chars")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: below minimum {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: above maximum {schema['maximum']}")
    return errors


def _type_ok(value: Any, t: str) -> bool:
    return {"object": isinstance(value, dict),
            "array": isinstance(value, list),
            "string": isinstance(value, str),
            "number": isinstance(value, (int, float))
                      and not isinstance(value, bool),
            "integer": isinstance(value, int)
                       and not isinstance(value, bool),
            "boolean": isinstance(value, bool),
            "null": value is None}.get(t, True)


def extract_json(text: str) -> Any:
    """Parse JSON from model text, tolerating code fences / prose wrapper."""
    text = (text or "").strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.I).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end + 1])
        raise


# ---------------------------------------------------------------------------
# client
# ---------------------------------------------------------------------------

Transport = Callable[[str, dict, dict, float], tuple]
"""transport(url, headers, payload, timeout_s) -> (status, headers, body)"""


def _urllib_transport(url, headers, payload, timeout_s):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={**headers, "Content-Type": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers or {}), exc.read()


class LLMClient:
    def __init__(self, config: LLMConfig,
                 transport: Optional[Transport] = None,
                 sleep: Callable[[float], None] = time.sleep):
        self.config = config
        self.transport = transport or _urllib_transport
        self.sleep = sleep
        self.usage = Usage()
        self.models_returned: list[str] = []  # actual model per response
        self._last_call_at: float | None = None

    # -- request builders -------------------------------------------------
    def _request(self, system: str, user):
        # user: str, or OpenAI-style content parts (text + image_url)
        # for multimodal/VLM calls (see vlm.py).
        cfg = self.config
        if cfg.kind == "anthropic":
            url = f"{cfg.base_url}/v1/messages"
            headers = {"x-api-key": cfg.api_key,
                       "anthropic-version": "2023-06-01",
                       "User-Agent": USER_AGENT, **cfg.extra_headers}
            payload = {"model": cfg.model, "system": system,
                       "messages": [{"role": "user", "content": user}],
                       "max_tokens": cfg.max_tokens,
                       "temperature": cfg.temperature}
        else:
            url = f"{cfg.base_url}/chat/completions"
            headers = {"Authorization": f"Bearer {cfg.api_key}",
                       "User-Agent": USER_AGENT, **cfg.extra_headers}
            payload = {"model": cfg.model,
                       "messages": [{"role": "system", "content": system},
                                    {"role": "user", "content": user}],
                       "max_tokens": cfg.max_tokens,
                       "temperature": cfg.temperature}
            if cfg.json_mode:
                payload["response_format"] = {"type": "json_object"}
            if cfg.provider == "openrouter":
                # Free reasoning models can burn the whole token budget
                # thinking; ask for minimal, excluded reasoning.
                payload["reasoning"] = {"effort": "low", "exclude": True}
        return url, headers, payload

    def _parse(self, body: bytes) -> tuple[str, int, int]:
        """Return (text, input_tokens, output_tokens) for either API.

        Also records the actual model the provider returned (router
        models like openrouter/free resolve to a concrete model; that
        name is what makes the run reproducible/auditable)."""
        try:
            data = json.loads(body)
        except (json.JSONDecodeError, TypeError) as exc:
            raise LLMError(f"non-JSON API response: {exc}")
        usage = data.get("usage") or {}
        actual = data.get("model")
        if actual and actual not in self.models_returned:
            self.models_returned.append(str(actual))
        if self.config.kind == "anthropic":
            text = "".join(block.get("text", "")
                           for block in data.get("content", [])
                           if isinstance(block, dict)
                           and block.get("type") == "text")
            return (text, int(usage.get("input_tokens") or 0),
                    int(usage.get("output_tokens") or 0))
        choices = data.get("choices") or []
        text = ""
        if choices:
            text = (choices[0].get("message") or {}).get("content") or ""
        return (text, int(usage.get("prompt_tokens") or 0),
                int(usage.get("completion_tokens") or 0))

    # -- cache --------------------------------------------------------------
    def _cache_key(self, system: str, user: str, schema_name: str) -> str:
        raw = "\x00".join([self.config.provider, self.config.model,
                           schema_name, system, user])
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _cache_read(self, key: str) -> Optional[dict]:
        if not self.config.cache_dir:
            return None
        path = Path(self.config.cache_dir) / f"{key}.json"
        if path.exists():
            try:
                return json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                return None
        return None

    def _cache_write(self, key: str, value: dict, usage: Usage) -> None:
        if not self.config.cache_dir:
            return
        path = Path(self.config.cache_dir)
        path.mkdir(parents=True, exist_ok=True)
        (path / f"{key}.json").write_text(json.dumps(
            {"provider": self.config.provider, "model": self.config.model,
             "response": value, "usage": usage.as_dict()},
            ensure_ascii=False), encoding="utf-8")

    # -- main entry ---------------------------------------------------------
    def chat_json(self, system: str, user: str, schema: dict,
                  schema_name: str = "response") -> dict:
        """One structured call. Raises LLMError on any failure."""
        self.usage.calls += 1
        key = self._cache_key(system, user, schema_name)
        cached = self._cache_read(key)
        if cached is not None and not validate_schema(
                cached.get("response"), schema):
            self.usage.cache_hits += 1
            return cached["response"]

        prompt = user
        last_error = ""
        for attempt in range(self.config.schema_retries + 1):
            try:
                text, in_tok, out_tok = self._call(system, prompt)
            except LLMError:
                self.usage.failures += 1
                raise
            self.usage.input_tokens += in_tok
            self.usage.output_tokens += out_tok
            self.usage.cost_usd = round(
                self.usage.cost_usd
                + self.config.cost_usd(in_tok, out_tok), 6)
            try:
                value = extract_json(text)
                errors = validate_schema(value, schema)
            except (json.JSONDecodeError, ValueError) as exc:
                value, errors = None, [f"unparseable JSON: {exc}"]
            if not errors:
                self._cache_write(key, value, Usage(
                    calls=1, input_tokens=in_tok, output_tokens=out_tok,
                    cost_usd=self.config.cost_usd(in_tok, out_tok)))
                return value
            last_error = "; ".join(errors[:5])
            prompt = (user + "\n\nYour previous reply was invalid: "
                      f"{last_error}. Reply with ONLY a JSON object "
                      "matching the required schema.")
        self.usage.failures += 1
        raise LLMError(f"schema validation failed after "
                       f"{self.config.schema_retries + 1} attempts: "
                       f"{last_error}")

    def _call(self, system: str, user) -> tuple[str, int, int]:
        url, headers, payload = self._request(system, user)
        delay = 1.0
        for attempt in range(self.config.max_retries + 1):
            if self.config.requests_per_minute and attempt == 0:
                interval = 60.0 / self.config.requests_per_minute
                now = time.monotonic()
                if self._last_call_at is not None:
                    wait = interval - (now - self._last_call_at)
                    if wait > 0:
                        self.sleep(wait)
                self._last_call_at = time.monotonic()
            self.usage.network_calls += 1
            try:
                status, resp_headers, body = self.transport(
                    url, headers, payload, self.config.timeout_s)
            except (OSError, TimeoutError) as exc:
                if attempt >= self.config.max_retries:
                    raise LLMError(f"transport error: {exc}")
                self.sleep(delay)
                delay *= 2
                continue
            if status == 200:
                return self._parse(body)
            retryable = status == 429 or status >= 500
            if retryable and attempt < self.config.max_retries:
                retry_after = (resp_headers or {}).get("Retry-After")
                try:
                    wait = float(retry_after) if retry_after else delay
                except (TypeError, ValueError):
                    wait = delay
                self.sleep(min(wait, 60.0))
                delay *= 2
                continue
            snippet = body[:300].decode("utf-8", "replace") \
                if isinstance(body, (bytes, bytearray)) else str(body)[:300]
            raise LLMError(f"HTTP {status} from {self.config.provider}: "
                           f"{snippet}")
        raise LLMError("unreachable retry loop")

    def summary(self) -> dict:
        return {"provider": self.config.provider,
                "model": self.config.model,
                "models_returned": list(self.models_returned),
                "pricing_configured": self.config.pricing_configured,
                **self.usage.as_dict()}
