import json
from typing import Any
import httpx

from app.config import GEMINI_API_KEY, GEMINI_MODEL, REQUEST_TIMEOUT_SECONDS
from app.services.mock_ai import mock_payload

SAFE_SYSTEM = """
You are BioNexus AI, an educational biotechnology assistant.
Explain clearly for university students. Distinguish evidence from uncertainty.
Do not diagnose or recommend treatment. Keep CRISPR and laboratory content conceptual.
Never output nucleotide guide sequences, target sequences, cloning instructions,
delivery parameters, wet-lab optimization settings, invented citations, or invented identifiers.
""".strip()


def _mode() -> str:
    import os
    mode = os.getenv("AI_MODE", "auto").strip().lower()
    return mode if mode in {"live", "mock", "auto"} else "auto"


def _mock(feature: str, topic: str, reason: str) -> dict:
    return {
        "ok": True,
        "mode": "mock",
        "notice": f"Demo data is shown because {reason}",
        "data": mock_payload(feature, topic),
    }


def _extract_text(payload: dict) -> str:
    candidates = payload.get("candidates") or []
    if not candidates:
        reason = payload.get("promptFeedback", {}).get("blockReason")
        raise ValueError(f"No Gemini candidate returned{f': {reason}' if reason else ''}.")
    parts = candidates[0].get("content", {}).get("parts", [])
    text = "\n".join(part.get("text", "") for part in parts if isinstance(part, dict)).strip()
    if not text:
        raise ValueError("Gemini returned an empty response.")
    return text


async def generate_structured(*, feature: str, topic: str, prompt: str,
                              schema: dict[str, Any], max_output_tokens: int = 1800) -> dict:
    mode = _mode()

    if mode == "mock":
        return _mock(feature, topic, "AI_MODE is set to mock.")

    if not GEMINI_API_KEY:
        if mode == "auto":
            return _mock(feature, topic, "no Gemini API key is configured.")
        return {"ok": False, "mode": "live", "error": "GEMINI_API_KEY is missing."}

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    payload = {
        "systemInstruction": {"parts": [{"text": SAFE_SYSTEM}]},
        "contents": [{"parts": [{"text": prompt[:18000]}]}],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": max_output_tokens,
            "responseMimeType": "application/json",
            "responseSchema": schema,
        },
    }
    headers = {"x-goog-api-key": GEMINI_API_KEY, "Content-Type": "application/json"}

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECONDS + 35, follow_redirects=True) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            raw = response.json()

        data = json.loads(_extract_text(raw))
        return {"ok": True, "mode": "live", "notice": "", "data": data}

    except httpx.HTTPStatusError as exc:
        status = exc.response.status_code
        if mode == "auto":
            reason = "the Gemini free-tier quota was reached." if status == 429 else f"Gemini returned HTTP {status}."
            return _mock(feature, topic, reason)
        messages = {
            429: "The Gemini free-tier quota has been reached.",
            401: "The Gemini API key was rejected.",
            403: "The Gemini API key or project permissions were rejected.",
            404: "The configured Gemini model was not found.",
        }
        return {"ok": False, "mode": "live", "error": messages.get(status, f"Gemini returned HTTP {status}.")}

    except Exception as exc:
        if mode == "auto":
            return _mock(feature, topic, f"the live AI request failed: {exc}")
        return {"ok": False, "mode": "live", "error": f"AI request failed: {exc}"}
