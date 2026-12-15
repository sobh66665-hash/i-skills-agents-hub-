import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "pies_queue.py"
spec = importlib.util.spec_from_file_location("pies_queue", MODULE_PATH)
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        q.STATE = root / "queue" / "state.json"
        q.LOCK = root / "queue" / ".queue.lock"

    def tearDown(self):
        self.tmp.cleanup()

    def order(self, **extra):
        data = {
            "project": "hub",
            "task_type": "hub_validation",
            "title": "Validate repository",
            "risk_tier": "GREEN",
            "authorization_ref": "owner-approved-test",
            "acceptance_criteria": ["sync and skill validation pass"],
            "idempotency_key": "hub-validation-v1",
            "max_spend_usd": 0,
        }
        data.update(extra)
        return data

    def test_enqueue_is_idempotent(self):
        first = q.enqueue(self.order())
        second = q.enqueue(self.order())
        self.assertEqual(first, second)
        self.assertEqual(len(q.read_state()["work_orders"]), 1)

    def test_nonzero_spend_rejected(self):
        with self.assertRaises(ValueError):
            q.enqueue(self.order(max_spend_usd=0.01))

    def test_hub_validation_rejects_unrecognized_criteria(self):
        with self.assertRaises(ValueError):
            q.enqueue(self.order(acceptance_criteria=["do something else"]))

    def test_missing_idempotency_rejected(self):
        data = self.order()
        del data["idempotency_key"]
        with self.assertRaises(ValueError):
            q.enqueue(data)

    def test_unknown_executor_is_blocked_without_execution(self):
        q.enqueue(self.order(task_type="portfolio_task"))
        result = q.process_one()
        self.assertEqual(result["status"], "BLOCKED")
        state = q.read_state()
        self.assertEqual(state["work_orders"][0]["attempts"], 1)

    def test_amber_work_is_blocked(self):
        q.enqueue(self.order(risk_tier="AMBER"))
        result = q.process_one()
        self.assertEqual(result["status"], "BLOCKED")

    def test_expired_claim_is_recovered_with_bounded_retry(self):
        q.enqueue(self.order(task_type="portfolio_task"))
        state = q.read_state()
        state["work_orders"][0]["status"] = "CLAIMED"
        state["work_orders"][0]["claimed_at"] = "2020-01-01T00:00:00+00:00"
        state["work_orders"][0]["attempts"] = 1
        q.write_state(state)
        result = q.process_one()
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(q.read_state()["work_orders"][0]["attempts"], 2)

    def test_empty_queue_is_idle(self):
        self.assertEqual(q.process_one()["status"], "IDLE")


if __name__ == "__main__":
    unittest.main()
