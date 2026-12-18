import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from executor_adapter import (
    AdapterError,
    MockAdapter,
    OpenAIResponsesAdapter,
    estimate_max_cost_usd,
)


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
        }
        with patch.dict(os.environ, env, clear=True):
            with self.assertRaisesRegex(AdapterError, "estimated cost"):
                OpenAIResponsesAdapter().execute("x" * 1000, max_output_tokens=1024)

    def test_invalid_output_limit_rejected(self):
        with self.assertRaisesRegex(AdapterError, "max_output_tokens"):
            OpenAIResponsesAdapter().execute("test", max_output_tokens=99999)

    def test_cost_estimate_is_nonzero(self):
        self.assertGreater(estimate_max_cost_usd("test", 128), 0)


if __name__ == "__main__":
    unittest.main()
