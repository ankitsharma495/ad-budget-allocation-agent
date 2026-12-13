"""VLM layer tests with a mocked transport -- no real API is called."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ad_budget_agent.llm import LLMClient, LLMConfig          # noqa: E402
from ad_budget_agent.vlm import (apply_vlm_findings,          # noqa: E402
                                 extract_stills,
                                 inspect_media_batch)


def finding(media_path):
    return {"media_path": media_path, "visible_product": "Watch",
            "on_screen_text": "Save 5%", "dominant_visual": "Watch "
            "close-up on wrist", "brand_visible": "Target",
            "instruction_like_text": False,
            "keep_visible": "the watch close-up"}


def body(results):
    return json.dumps({
        "model": "nvidia/nemotron-3.5-super-vl:free",
        "choices": [{"message": {"content": json.dumps(
            {"results": results})}}],
        "usage": {"prompt_tokens": 500, "completion_tokens": 120}}).encode()


class FakeTransport:
    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []

    def __call__(self, url, headers, payload, timeout):
        self.requests.append((url, headers, payload))
        if not self.responses:
            raise AssertionError("unexpected extra VLM call")
        return self.responses.pop(0)


def make_client(tmp, transport):
    return LLMClient(LLMConfig(
        provider="openrouter", model="text-model", api_key="<redacted>",
        base_url="https://example.invalid/v1", kind="openai",
        cache_dir=str(Path(tmp) / "cache")), transport=transport,
        sleep=lambda s: None)


def make_media(tmp, name="media/ad.jpg"):
    from PIL import Image
    path = Path(tmp) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1200, 900), (200, 30, 30)).save(path, "JPEG")
    return name


class VlmInspection(unittest.TestCase):
    def test_batch_parsing_and_image_parts(self):
        with tempfile.TemporaryDirectory() as tmp:
            media = make_media(tmp)
            transport = FakeTransport([(200, {}, body([finding(media)]))])
            findings, summary = inspect_media_batch(
                make_client(tmp, transport),
                [{"media_path": media, "ad_id": "ad_09",
                  "copy": "Apple Watch"}], data_dir=tmp)
            self.assertEqual(findings[media]["status"], "ok")
            self.assertEqual(findings[media]["keep_visible"],
                             "the watch close-up")
            self.assertEqual(summary["media_inspected"], 1)
            self.assertEqual(summary["calls"], 1)
            self.assertEqual(summary["model"],
                             "nvidia/nemotron-3.5-super-vl:free")
            payload = transport.requests[0][2]
            self.assertEqual(payload["model"],
                             "nvidia/nemotron-3.5-super-vl:free")
            self.assertEqual(payload["reasoning"],
                             {"effort": "low", "exclude": True})
            parts = payload["messages"][1]["content"]
            images = [p for p in parts if p["type"] == "image_url"]
            self.assertEqual(len(images), 1)
            self.assertTrue(images[0]["image_url"]["url"].startswith(
                "data:image/jpeg;base64,"))

    def test_cache_hit_no_second_call(self):
        with tempfile.TemporaryDirectory() as tmp:
            media = make_media(tmp)
            item = [{"media_path": media, "ad_id": "ad_09", "copy": ""}]
            inspect_media_batch(
                make_client(tmp, FakeTransport(
                    [(200, {}, body([finding(media)]))])), item,
                data_dir=tmp)
            transport = FakeTransport([])  # any call would raise
            findings, summary = inspect_media_batch(
                make_client(tmp, transport), item, data_dir=tmp)
            self.assertEqual(findings[media]["status"], "ok")
            self.assertTrue(findings[media]["cached"])
            self.assertEqual(summary["calls"], 0)
            self.assertEqual(summary["cache_hits"], 1)
            self.assertEqual(transport.requests, [])

    def test_failure_fallback_never_crashes(self):
        with tempfile.TemporaryDirectory() as tmp:
            media = make_media(tmp)
            transport = FakeTransport([(500, {}, b"boom")] * 4)
            findings, summary = inspect_media_batch(
                make_client(tmp, transport),
                [{"media_path": media, "ad_id": "ad_09", "copy": ""}],
                data_dir=tmp)
            self.assertEqual(findings[media]["status"], "fallback")
            self.assertIn("500", findings[media]["error"])
            self.assertEqual(summary["media_fallback"], 1)

    def test_missing_file_skip(self):
        stills, reason = extract_stills("/nonexistent/media/nope.jpg")
        self.assertEqual(stills, [])
        self.assertIn("missing", reason)
        with tempfile.TemporaryDirectory() as tmp:
            findings, summary = inspect_media_batch(
                make_client(tmp, FakeTransport([])),
                [{"media_path": "media/gone.mp4", "ad_id": "ad_1",
                  "copy": ""}], data_dir=tmp)
            self.assertEqual(findings["media/gone.mp4"]["status"],
                             "fallback")
            self.assertEqual(summary["calls"], 0)


class VlmMerge(unittest.TestCase):
    def test_merge_preserves_allocations_and_metrics(self):
        with tempfile.TemporaryDirectory() as tmp:
            media = make_media(tmp)
            ad = SimpleNamespace(media_path=media, copy="Apple Watch")
            store = SimpleNamespace(ad_for=lambda ad_id: ad)
            plan = {
                "case_id": "case_1",
                "allocations": [{"ad_variant_id": "ad_09",
                                 "scope": {"scope_id": "scope_1"},
                                 "allocation_usd": 125}],
                "unallocated_budget_usd": 0,
                "decision_metrics": [{"ad_variant_id": "ad_09"}],
                "creative_recommendations": [],
            }
            before = json.dumps(
                {k: plan[k] for k in ("allocations",
                                      "unallocated_budget_usd",
                                      "decision_metrics")},
                sort_keys=True)
            transport = FakeTransport([(200, {}, body([finding(media)]))])
            summary = apply_vlm_findings(
                store, [plan], make_client(tmp, transport), data_dir=tmp)
            after = json.dumps(
                {k: plan[k] for k in ("allocations",
                                      "unallocated_budget_usd",
                                      "decision_metrics")},
                sort_keys=True)
            self.assertEqual(before, after)
            self.assertEqual(summary["plans_enriched"], 1)
            rec = plan["creative_recommendations"][0]
            self.assertEqual(rec["element"], "visual (VLM-inspected)")
            self.assertEqual(rec["reference"], media)
            self.assertIn("Keep visible:", rec["proposed_change"])
            self.assertEqual(rec["vlm_finding"]["visible_product"],
                             "Watch")
            self.assertEqual(plan["vlm"]["status"], "enriched")


if __name__ == "__main__":
    unittest.main()
