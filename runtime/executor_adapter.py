"""Cost-gated executor adapters for PIES.

The OpenAI adapter is deliberately disabled unless all explicit environment
gates and both budget limits are supplied. Tests use MockAdapter only.
"""
from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Protocol

MODEL_ID = "gpt-6-luna"
API_URL = "https://api.openai.com/v1/responses"
INPUT_USD_PER_MILLION = 0.10
OUTPUT_USD_PER_MILLION = 0.50


class AdapterError(RuntimeError):
    """Safe-to-display adapter failure; never includes credentials."""


class ExecutorAdapter(Protocol):
    def execute(self, prompt: str, *, max_output_tokens: int = 1024) -> dict:
        ...


@dataclass(frozen=True)
class Budget:
    task_usd: float
    monthly_usd: float


def _enabled(value: str | None) -> bool:
    return (value or "").strip().lower() == "true"


def _read_budget() -> Budget:
    try:
        task = float(os.environ["PIES_TASK_BUDGET_USD"])
        monthly = float(os.environ["PIES_MONTHLY_BUDGET_USD"])
    except (KeyError, ValueError) as exc:
        raise AdapterError("Paid execution blocked: explicit task and monthly budgets are required.") from exc
    if not math.isfinite(task) or not math.isfinite(monthly) or task <= 0 or monthly <= 0:
        raise AdapterError("Paid execution blocked: budgets must be finite positive amounts.")
    return Budget(task_usd=task, monthly_usd=monthly)


def estimate_max_cost_usd(prompt: str, max_output_tokens: int) -> float:
    # Conservative preflight estimate: two tokens per Unicode code point.
    input_tokens = len(prompt) * 2
    return (
        input_tokens * INPUT_USD_PER_MILLION
        + max_output_tokens * OUTPUT_USD_PER_MILLION
    ) / 1_000_000


class MockAdapter:
    """Deterministic no-network adapter for tests and local dry runs."""

    def execute(self, prompt: str, *, max_output_tokens: int = 1024) -> dict:
        if not isinstance(prompt, str) or not prompt.strip():
            raise AdapterError("Prompt must be a non-empty string.")
        return {
            "model": "mock",
            "output_text": "MOCK_OK",
            "usage": {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0},
            "cost_usd": 0.0,
            "provider_request_id": None,
            "mock": True,
        }


class OpenAIResponsesAdapter:
    """GPT-6 Luna Responses API adapter with opt-in and budget gates."""

    def __init__(self, *, timeout_seconds: int = 30):
        self.timeout_seconds = timeout_seconds

    def execute(self, prompt: str, *, max_output_tokens: int = 1024) -> dict:
        if not isinstance(prompt, str) or not prompt.strip():
            raise AdapterError("Prompt must be a non-empty string.")
        if not 1 <= max_output_tokens <= 4096:
            raise AdapterError("max_output_tokens must be between 1 and 4096.")

        # All gates are checked before reading or using the API credential.
        if not _enabled(os.getenv("PIES_OPENAI_API_ENABLED")):
            raise AdapterError("Paid execution is disabled: PIES_OPENAI_API_ENABLED is not true.")
        if not _enabled(os.getenv("PIES_PAID_API_APPROVED")):
            raise AdapterError("Paid execution blocked: explicit owner approval flag is missing.")

        budget = _read_budget()
        estimated = estimate_max_cost_usd(prompt, max_output_tokens)
        if estimated > budget.task_usd or estimated > budget.monthly_usd:
            raise AdapterError("Paid execution blocked: conservative estimated cost exceeds an approved budget.")

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise AdapterError("Paid execution blocked: OPENAI_API_KEY is not configured.")

        body = json.dumps({
            "model": MODEL_ID,
            "input": prompt,
            "max_output_tokens": max_output_tokens,
        }).encode("utf-8")
        request = urllib.request.Request(
            API_URL,
            data=body,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                payload = json.loads(response.read().decode("utf-8"))
                request_id = response.headers.get("x-request-id")
        except urllib.error.HTTPError as exc:
            # Do not surface provider response bodies, which may contain sensitive data.
            raise AdapterError(f"OpenAI API request failed with HTTP {exc.code}.") from None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError):
            raise AdapterError("OpenAI API request failed due to a network, timeout, or response-format error.") from None

        usage = payload.get("usage") or {}
        input_tokens = int(usage.get("input_tokens", 0))
        output_tokens = int(usage.get("output_tokens", 0))
        if input_tokens < 0 or output_tokens < 0:
            raise AdapterError("OpenAI API returned invalid token usage.")

        cost = (
            input_tokens * INPUT_USD_PER_MILLION
            + output_tokens * OUTPUT_USD_PER_MILLION
        ) / 1_000_000

        output_text = payload.get("output_text")
        if output_text is None:
            chunks = []
            for item in payload.get("output", []):
                for content in item.get("content", []):
                    if content.get("type") == "output_text":
                        chunks.append(content.get("text", ""))
            output_text = "".join(chunks)

        # Return a compact audit record; never log prompt, response body, or API key.
        return {
            "model": MODEL_ID,
            "output_text": output_text,
            "usage": {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": int(usage.get("total_tokens", input_tokens + output_tokens)),
            },
            "cost_usd": round(cost, 10),
            "provider_request_id": request_id,
            "mock": False,
        }
