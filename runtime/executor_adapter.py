"""Cost-gated executor adapters for PIES.

The paid adapter is disabled unless explicit owner gates, finite budgets,
a persistent cumulative usage ledger, and an API key are configured.
"""
from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Protocol

from usage_ledger import LedgerError, MonthlyBudgetExceeded, UsageLedger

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
    except (KeyError, ValueError):
        raise AdapterError("Paid execution blocked: explicit task and monthly budgets are required.") from None
    if not math.isfinite(task) or not math.isfinite(monthly) or task <= 0 or monthly <= 0:
        raise AdapterError("Paid execution blocked: budgets must be finite positive amounts.")
    return Budget(task_usd=task, monthly_usd=monthly)


def estimate_max_cost_usd(prompt: str, max_output_tokens: int) -> float:
    # Deliberately high input estimate; exact tokenization is provider-controlled.
    input_tokens = len(prompt.encode("utf-8")) * 4
    return (
        input_tokens * INPUT_USD_PER_MILLION
        + max_output_tokens * OUTPUT_USD_PER_MILLION
    ) / 1_000_000


class MockAdapter:
    """Deterministic no-network adapter for tests and local dry runs."""

    def execute(self, prompt: str, *, max_output_tokens: int = 1024) -> dict:
        if not isinstance(prompt, str) or not prompt.strip():
            raise AdapterError("Prompt must be a non-empty string.")
        if not 1 <= max_output_tokens <= 4096:
            raise AdapterError("max_output_tokens must be between 1 and 4096.")
        return {
            "model": "mock",
            "output_text": "MOCK_OK",
            "usage": {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0},
            "cost_usd": 0.0,
            "provider_request_id": None,
            "mock": True,
        }


class OpenAIResponsesAdapter:
    """GPT-6 Luna Responses API adapter with opt-in and cumulative budget gates."""

    def __init__(self, *, timeout_seconds: int = 30):
        self.timeout_seconds = timeout_seconds

    def execute(self, prompt: str, *, max_output_tokens: int = 1024) -> dict:
        if not isinstance(prompt, str) or not prompt.strip():
            raise AdapterError("Prompt must be a non-empty string.")
        if not 1 <= max_output_tokens <= 4096:
            raise AdapterError("max_output_tokens must be between 1 and 4096.")

        if not _enabled(os.getenv("PIES_OPENAI_API_ENABLED")):
            raise AdapterError("Paid execution is disabled: PIES_OPENAI_API_ENABLED is not true.")
        if not _enabled(os.getenv("PIES_PAID_API_APPROVED")):
            raise AdapterError("Paid execution blocked: explicit owner approval flag is missing.")

        budget = _read_budget()
        estimated = estimate_max_cost_usd(prompt, max_output_tokens)
        if estimated > budget.task_usd:
            raise AdapterError("Paid execution blocked: conservative estimated cost exceeds the task budget.")

        ledger_path = os.getenv("PIES_USAGE_LEDGER_PATH")
        if not ledger_path:
            raise AdapterError("Paid execution blocked: persistent cumulative usage ledger is required.")
        try:
            ledger = UsageLedger(ledger_path)
            reservation_id = ledger.reserve(
                amount_usd=estimated,
                monthly_limit_usd=budget.monthly_usd,
            )
        except MonthlyBudgetExceeded:
            raise AdapterError("Paid execution blocked: cumulative monthly budget would be exceeded.") from None
        except LedgerError:
            raise AdapterError("Paid execution blocked: usage ledger is unavailable or unsafe.") from None

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            ledger.mark_uncertain(reservation_id)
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
            ledger.mark_uncertain(reservation_id)
            raise AdapterError(f"OpenAI API request failed with HTTP {exc.code}; reserved usage retained conservatively.") from None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError):
            ledger.mark_uncertain(reservation_id)
            raise AdapterError("OpenAI API request failed; reserved usage retained conservatively.") from None

        try:
            usage = payload.get("usage") or {}
            input_tokens = int(usage.get("input_tokens", 0))
            output_tokens = int(usage.get("output_tokens", 0))
            if input_tokens < 0 or output_tokens < 0:
                raise ValueError("negative usage")
            cost = (
                input_tokens * INPUT_USD_PER_MILLION
                + output_tokens * OUTPUT_USD_PER_MILLION
            ) / 1_000_000
            ledger.settle(reservation_id, actual_cost_usd=cost)
        except (AttributeError, TypeError, ValueError, LedgerError):
            ledger.mark_uncertain(reservation_id)
            raise AdapterError("Provider usage could not be safely reconciled; reservation retained.") from None

        output_text = payload.get("output_text")
        if output_text is None:
            chunks = []
            for item in payload.get("output", []):
                for part in item.get("content", []):
                    if part.get("type") == "output_text":
                        chunks.append(part.get("text", ""))
            output_text = "".join(chunks)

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
            "usage_reservation_id": reservation_id,
            "mock": False,
        }
