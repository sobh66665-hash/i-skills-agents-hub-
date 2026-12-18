#!/usr/bin/env python3
"""Disposable-database, multi-session concurrency test for the PIES ledger."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import os, subprocess, sys, uuid

MONTH = "2999-01-01"
LIMIT, AMOUNT, WORKERS = "1.00", "0.20", 10

def main():
    dsn = os.environ.get("PIES_TEST_DATABASE_URL")
    if not dsn or os.environ.get("PIES_TEST_DATABASE_CONFIRMATION") != "DISPOSABLE_ONLY" or os.environ.get("PIES_TEST_DATABASE_ALLOW_RESET") != "true":
        print("REFUSED: requires PIES_TEST_DATABASE_URL, confirmation=DISPOSABLE_ONLY, and ALLOW_RESET=true.")
        return 2

    def psql(sql, role=False):
        if role:
            sql = "set role service_role;\n" + sql
        return subprocess.run(
            ["psql", "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "--dbname", dsn],
            input=sql, text=True, capture_output=True
        )

    setup = psql("""
      delete from pies_private.usage_reservations where billing_month = date '2999-01-01';
      insert into pies_private.monthly_usage
        (billing_month, monthly_limit_usd, reserved_usd, settled_usd)
      values (date '2999-01-01', 1.00, 0, 0)
      on conflict (billing_month) do update
        set monthly_limit_usd = excluded.monthly_limit_usd,
            reserved_usd = 0, settled_usd = 0, updated_at = now();
    """)
    if setup.returncode:
        print("FAIL: setup failed:", setup.stderr.strip())
        return 1

    run_id = uuid.uuid4().hex
    def reserve(i):
        key = "parallel-" + run_id + "-" + str(i)
        result = psql("select pies_private.reserve_usage(date '2999-01-01', '" + key + "', 0.20, 1.00);", role=True)
        return result.returncode == 0, result.stderr.strip()

    accepted = rejected = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(reserve, i) for i in range(WORKERS)]
        for future in as_completed(futures):
            ok, error = future.result()
            if ok:
                accepted += 1
            elif "monthly usage budget exceeded" in error:
                rejected += 1
            else:
                print("FAIL: unexpected database error:", error)
                return 1

    totals = psql("""
      select reserved_usd::text || '|' || settled_usd::text || '|' || count(r.reservation_id)::text
      from pies_private.monthly_usage m
      left join pies_private.usage_reservations r using (billing_month)
      where m.billing_month = date '2999-01-01'
      group by m.reserved_usd, m.settled_usd;
    """)
    if totals.returncode:
        print("FAIL: totals query failed:", totals.stderr.strip())
        return 1
    values = totals.stdout.strip().split("|")
    if accepted != 5 or rejected != 5 or len(values) != 3 or values[0] != "1.00000000" or values[2] != "5":
        print("FAIL: accepted=%s rejected=%s totals=%s" % (accepted, rejected, totals.stdout.strip()))
        return 1
    print("PASS: ten independent sessions; five accepted, five rejected; reserved total exactly $1.00.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
