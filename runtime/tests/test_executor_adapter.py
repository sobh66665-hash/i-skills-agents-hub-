import os
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from executor_adapter import (
    AdapterError,
    MockAdapter,
    OpenAIResponsesAdapter,
    estimate_max_cost_usd,
)
from usage_ledger import MonthlyBudgetExceeded, UsageLedger


class AdapterTests(unittest.TestCase):
    def test_mock_adapter_is_free_and_deterministic(self):
        result = MockAdapter().execute("test prompt")
        self.assertEqual(result["output_text"], "MOCK_OK")
        self.assertEqual(result["cost_usd"], 0.0)
        self.assertTrue(result["mock"])

    def test_mock_rejects_empty_prompt(self):
        with self.assertRaises(AdapterError):
            MockAdapter().execute("  ")

    def test_openai_is_disabled_by_default(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(AdapterError, "disabled"):
                OpenAIResponsesAdapter().execute("test")

    def test_openai_requires_explicit_paid_approval(self):
        env = {
            "PIES_OPENAI_API_ENABLED": "true",
            "PIES_PAID_API_APPROVED": "false",
            "PIES_TASK_BUDGET_USD": "1",
            "PIES_MONTHLY_BUDGET_USD": "5",
            "OPENAI_API_KEY": "test-secret",
        }
        with patch.dict(os.environ, env, clear=True):
            with self.assertRaisesRegex(AdapterError, "approval"):
                OpenAIResponsesAdapter().execute("test")

    def test_openai_requires_both_budgets_before_key(self):
        env = {
            "PIES_OPENAI_API_ENABLED": "true",
            "PIES_PAID_API_APPROVED": "true",
            "OPENAI_API_KEY": "test-secret",
        }
        with patch.dict(os.environ, env, clear=True):
            with self.assertRaisesRegex(AdapterError, "budgets"):
                OpenAIResponsesAdapter().execute("test")

    def test_budget_preflight_blocks_before_network(self):
        env = {
            "PIES_OPENAI_API_ENABLED": "true",
            "PIES_PAID_API_APPROVED": "true",
            "PIES_TASK_BUDGET_USD": "0.0000001",
            "PIES_MONTHLY_BUDGET_USD": "1",
            "OPENAI_API_KEY": "test-secret",
            "PIES_USAGE_LEDGER_PATH": "/tmp/pies-test-ledger.sqlite3",
        }
        with patch.dict(os.environ, env, clear=True):
            with patch("executor_adapter.urllib.request.urlopen") as network:
                with self.assertRaisesRegex(AdapterError, "task budget"):
                    OpenAIResponsesAdapter().execute("x" * 1000, max_output_tokens=1024)
                network.assert_not_called()

    def test_openai_requires_persistent_ledger_before_network(self):
        env = {
            "PIES_OPENAI_API_ENABLED": "true",
            "PIES_PAID_API_APPROVED": "true",
            "PIES_TASK_BUDGET_USD": "1",
            "PIES_MONTHLY_BUDGET_USD": "5",
            "OPENAI_API_KEY": "test-secret",
        }
        with patch.dict(os.environ, env, clear=True):
            with patch("executor_adapter.urllib.request.urlopen") as network:
                with self.assertRaisesRegex(AdapterError, "ledger"):
                    OpenAIResponsesAdapter().execute("test")
                network.assert_not_called()

    def test_monthly_cumulative_cap_blocks_before_network(self):
        with tempfile.TemporaryDirectory() as temp:
            path = str(Path(temp) / "usage.sqlite3")
            UsageLedger(path).reserve(amount_usd=0.0001, monthly_limit_usd=0.0005)
            env = {
                "PIES_OPENAI_API_ENABLED": "true",
                "PIES_PAID_API_APPROVED": "true",
                "PIES_TASK_BUDGET_USD": "1",
                "PIES_MONTHLY_BUDGET_USD": "0.0005",
                "OPENAI_API_KEY": "test-secret",
                "PIES_USAGE_LEDGER_PATH": path,
            }
            with patch.dict(os.environ, env, clear=True):
                with patch("executor_adapter.urllib.request.urlopen") as network:
                    with self.assertRaisesRegex(AdapterError, "cumulative monthly"):
                        OpenAIResponsesAdapter().execute("test")
                    network.assert_not_called()

    def test_invalid_output_limit_rejected(self):
        with self.assertRaisesRegex(AdapterError, "max_output_tokens"):
            OpenAIResponsesAdapter().execute("test", max_output_tokens=99999)

    def test_cost_estimate_is_nonzero(self):
        self.assertGreater(estimate_max_cost_usd("test", 128), 0)


class UsageLedgerTests(unittest.TestCase):
    def test_reservations_accumulate_and_settle_to_actual(self):
        with tempfile.TemporaryDirectory() as temp:
            path = str(Path(temp) / "usage.sqlite3")
            ledger = UsageLedger(path)
            reservation = ledger.reserve(
                amount_usd=0.4, monthly_limit_usd=1.0, billing_month="2026-12"
            )
            ledger.settle(reservation, actual_cost_usd=0.3)
            ledger.reserve(amount_usd=0.6, monthly_limit_usd=1.0, billing_month="2026-12")
            with self.assertRaises(MonthlyBudgetExceeded):
                ledger.reserve(amount_usd=0.11, monthly_limit_usd=1.0, billing_month="2026-12")

    def test_uncertain_reservation_stays_counted(self):
        with tempfile.TemporaryDirectory() as temp:
            path = str(Path(temp) / "usage.sqlite3")
            ledger = UsageLedger(path)
            reservation = ledger.reserve(
                amount_usd=0.7, monthly_limit_usd=1.0, billing_month="2026-12"
            )
            ledger.mark_uncertain(reservation)
            with self.assertRaises(MonthlyBudgetExceeded):
                ledger.reserve(amount_usd=0.31, monthly_limit_usd=1.0, billing_month="2026-12")

    def test_concurrent_reservations_cannot_oversubscribe_monthly_cap(self):
        with tempfile.TemporaryDirectory() as temp:
            path = str(Path(temp) / "usage.sqlite3")
            UsageLedger(path)  # initialize schema before workers race
            barrier = threading.Barrier(10)

            def reserve_one(_):
                barrier.wait()
                try:
                    UsageLedger(path).reserve(
                        amount_usd=0.2, monthly_limit_usd=1.0, billing_month="2026-12"
                    )
                    return True
                except MonthlyBudgetExceeded:
                    return False

            with ThreadPoolExecutor(max_workers=10) as pool:
                outcomes = list(pool.map(reserve_one, range(10)))
            self.assertEqual(sum(outcomes), 5)


if __name__ == "__main__":
    unittest.main()
