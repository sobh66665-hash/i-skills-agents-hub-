"""Concurrency-safe monthly usage reservations for the PIES executor.

SQLite uses BEGIN IMMEDIATE so concurrent workers cannot reserve against the
same stale monthly total. Reservations remain charged as "uncertain" if a
network attempt fails after reservation; this fails closed.
"""
from __future__ import annotations

import math
import os
import sqlite3
from contextlib import closing
import uuid
from datetime import datetime, timezone
from pathlib import Path


class LedgerError(RuntimeError):
    """Safe ledger failure."""


class MonthlyBudgetExceeded(LedgerError):
    """The cumulative monthly cap would be exceeded."""


def current_utc_month() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m")


class UsageLedger:
    def __init__(self, path: str):
        if not isinstance(path, str) or not path.strip():
            raise LedgerError("A persistent usage-ledger path is required.")
        if path == ":memory:":
            raise LedgerError("An in-memory ledger is not persistent and cannot enforce a monthly cap.")
        self.path = str(Path(path).expanduser().resolve())
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        try:
            with closing(self._connect()) as db:
                db.execute("""
                    CREATE TABLE IF NOT EXISTS usage_reservations (
                        reservation_id TEXT PRIMARY KEY,
                        billing_month TEXT NOT NULL,
                        amount_usd REAL NOT NULL CHECK(amount_usd >= 0),
                        status TEXT NOT NULL CHECK(status IN ('reserved','settled','uncertain')),
                        created_at TEXT NOT NULL,
                        updated_at TEXT NOT NULL
                    )
                """)
                db.execute(
                    "CREATE INDEX IF NOT EXISTS idx_usage_month ON usage_reservations(billing_month, status)"
                )
            os.chmod(self.path, 0o600)
        except (sqlite3.Error, OSError):
            raise LedgerError("Unable to initialize the usage ledger.") from None

    def _connect(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        db.execute("PRAGMA busy_timeout=30000")
        db.execute("PRAGMA synchronous=FULL")
        return db

    @staticmethod
    def _valid_amount(amount: float) -> bool:
        return isinstance(amount, (int, float)) and math.isfinite(amount) and amount > 0

    def reserve(self, *, amount_usd: float, monthly_limit_usd: float, billing_month: str | None = None) -> str:
        if not self._valid_amount(amount_usd) or not self._valid_amount(monthly_limit_usd):
            raise LedgerError("Ledger amounts must be finite positive values.")
        month = billing_month or current_utc_month()
        now = datetime.now(timezone.utc).isoformat()
        reservation_id = uuid.uuid4().hex
        try:
            with closing(self._connect()) as db:
                db.execute("BEGIN IMMEDIATE")
                row = db.execute(
                    "SELECT COALESCE(SUM(amount_usd), 0) FROM usage_reservations WHERE billing_month = ?",
                    (month,),
                ).fetchone()
                committed_and_reserved = float(row[0] or 0)
                if committed_and_reserved + amount_usd > monthly_limit_usd + 1e-12:
                    db.rollback()
                    raise MonthlyBudgetExceeded(
                        "Paid execution blocked: cumulative monthly budget would be exceeded."
                    )
                db.execute(
                    """INSERT INTO usage_reservations
                       (reservation_id, billing_month, amount_usd, status, created_at, updated_at)
                       VALUES (?, ?, ?, 'reserved', ?, ?)""",
                    (reservation_id, month, float(amount_usd), now, now),
                )
                db.commit()
            return reservation_id
        except MonthlyBudgetExceeded:
            raise
        except sqlite3.Error:
            raise LedgerError("Unable to reserve monthly usage safely.") from None

    def settle(self, reservation_id: str, *, actual_cost_usd: float) -> None:
        if not self._valid_amount(actual_cost_usd) and actual_cost_usd != 0:
            raise LedgerError("Actual usage cost must be a finite non-negative value.")
        now = datetime.now(timezone.utc).isoformat()
        try:
            with closing(self._connect()) as db:
                db.execute("BEGIN IMMEDIATE")
                cur = db.execute(
                    """UPDATE usage_reservations
                       SET amount_usd = ?, status = 'settled', updated_at = ?
                       WHERE reservation_id = ? AND status = 'reserved'""",
                    (float(actual_cost_usd), now, reservation_id),
                )
                if cur.rowcount != 1:
                    db.rollback()
                    raise LedgerError("Usage reservation could not be settled.")
                db.commit()
        except LedgerError:
            raise
        except sqlite3.Error:
            raise LedgerError("Unable to settle monthly usage safely.") from None

    def mark_uncertain(self, reservation_id: str) -> None:
        now = datetime.now(timezone.utc).isoformat()
        try:
            with closing(self._connect()) as db:
                db.execute("BEGIN IMMEDIATE")
                db.execute(
                    """UPDATE usage_reservations SET status = 'uncertain', updated_at = ?
                       WHERE reservation_id = ? AND status = 'reserved'""",
                    (now, reservation_id),
                )
                db.commit()
        except sqlite3.Error:
            raise LedgerError("Unable to preserve uncertain usage reservation.") from None
