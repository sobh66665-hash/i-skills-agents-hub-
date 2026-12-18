-- pgTAP tests for the PIES usage-ledger migration.
-- Run only in a disposable Supabase/PostgreSQL test database:
--   supabase test db
begin;
select plan(13);

select has_schema('pies_private', 'private ledger schema exists');
select has_table('pies_private', 'monthly_usage', 'monthly totals table exists');
select has_table('pies_private', 'usage_reservations', 'reservation table exists');
select ok(not has_table_privilege('anon', 'pies_private.monthly_usage', 'select'),
          'anon cannot read monthly totals');
select ok(not has_table_privilege('authenticated', 'pies_private.usage_reservations', 'select'),
          'authenticated cannot read reservations');
select ok(has_function_privilege('service_role',
          'pies_private.reserve_usage(date,text,numeric,numeric)', 'execute'),
          'service_role can reserve');
select ok(not has_function_privilege('anon',
          'pies_private.reserve_usage(date,text,numeric,numeric)', 'execute'),
          'anon cannot reserve');
select ok(not has_function_privilege('authenticated',
          'pies_private.reserve_usage(date,text,numeric,numeric)', 'execute'),
          'authenticated cannot reserve');

set local role service_role;
select lives_ok(
  $$select pies_private.reserve_usage(date '2099-01-01','idem-a',0.40,1.00)$$,
  'first reservation succeeds'
);
reset role;

select is(
  (select count(*)::int from pies_private.usage_reservations
    where billing_month = date '2099-01-01' and idempotency_key = 'idem-a'),
  1, 'reservation persisted once'
);

set local role service_role;
select is(
  pies_private.reserve_usage(date '2099-01-01','idem-a',0.40,1.00),
  (select reservation_id from pies_private.usage_reservations
    where billing_month = date '2099-01-01' and idempotency_key = 'idem-a'),
  'same idempotency key returns same reservation'
);
select throws_ok(
  $$select pies_private.reserve_usage(date '2099-01-01','idem-b',0.61,1.00)$$,
  'P0001', 'monthly usage budget exceeded', 'cap blocks over-reservation'
);
reset role;

select lives_ok(
  $$select pies_private.mark_usage_uncertain(
      (select reservation_id from pies_private.usage_reservations
       where billing_month = date '2099-01-01' and idempotency_key = 'idem-a'))$$,
  'uncertain state is recorded without releasing reserve'
);
select is(
  (select status from pies_private.usage_reservations
    where billing_month = date '2099-01-01' and idempotency_key = 'idem-a'),
  'uncertain', 'uncertain reservation remains recorded'
);

select * from finish();
rollback;
