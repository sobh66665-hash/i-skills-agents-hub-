-- PIES shared usage ledger for Supabase/PostgreSQL.
-- Apply only to a dedicated Supabase project after review. This migration does
-- not connect a project, create credentials, or enable paid API execution.

begin;

create schema if not exists pies_private;

create table pies_private.monthly_usage (
    billing_month date primary key,
    monthly_limit_usd numeric(18,8) not null check (monthly_limit_usd > 0),
    reserved_usd numeric(18,8) not null default 0 check (reserved_usd >= 0),
    settled_usd numeric(18,8) not null default 0 check (settled_usd >= 0),
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now(),
    check (extract(day from billing_month) = 1)
);

create table pies_private.usage_reservations (
    reservation_id uuid primary key default gen_random_uuid(),
    billing_month date not null references pies_private.monthly_usage(billing_month),
    idempotency_key text not null check (length(idempotency_key) between 1 and 200),
    reserved_usd numeric(18,8) not null check (reserved_usd > 0),
    actual_usd numeric(18,8) check (actual_usd is null or actual_usd >= 0),
    status text not null check (status in ('reserved','settled','uncertain')),
    provider_request_id text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now(),
    unique (billing_month, idempotency_key)
);

create index usage_reservations_month_status_idx
    on pies_private.usage_reservations (billing_month, status);

alter table pies_private.monthly_usage enable row level security;
alter table pies_private.usage_reservations enable row level security;

revoke all on schema pies_private from public, anon, authenticated;
revoke all on all tables in schema pies_private from public, anon, authenticated;
revoke all on all sequences in schema pies_private from public, anon, authenticated;

create or replace function pies_private.reserve_usage(
    p_billing_month date,
    p_idempotency_key text,
    p_estimated_usd numeric,
    p_monthly_limit_usd numeric
) returns uuid
language plpgsql
security definer
set search_path = pg_catalog, pies_private
as $$
declare
    v_row pies_private.monthly_usage%rowtype;
    v_existing pies_private.usage_reservations%rowtype;
    v_id uuid;
begin
    if p_billing_month is null or extract(day from p_billing_month) <> 1
       or p_idempotency_key is null or length(p_idempotency_key) not between 1 and 200
       or p_estimated_usd is null or p_estimated_usd <= 0
       or p_monthly_limit_usd is null or p_monthly_limit_usd <= 0 then
        raise exception 'invalid reservation arguments' using errcode = '22023';
    end if;

    insert into pies_private.monthly_usage (billing_month, monthly_limit_usd)
    values (p_billing_month, p_monthly_limit_usd)
    on conflict (billing_month) do nothing;

    select * into v_row
      from pies_private.monthly_usage
     where billing_month = p_billing_month
     for update;

    if v_row.monthly_limit_usd <> p_monthly_limit_usd then
        raise exception 'monthly limit mismatch for existing billing month' using errcode = '22023';
    end if;

    select * into v_existing
      from pies_private.usage_reservations
     where billing_month = p_billing_month
       and idempotency_key = p_idempotency_key;

    if found then
        if v_existing.reserved_usd <> p_estimated_usd then
            raise exception 'idempotency key reused with different amount' using errcode = '22023';
        end if;
        return v_existing.reservation_id;
    end if;

    if v_row.reserved_usd + v_row.settled_usd + p_estimated_usd > v_row.monthly_limit_usd then
        raise exception 'monthly usage budget exceeded' using errcode = 'P0001';
    end if;

    insert into pies_private.usage_reservations
        (billing_month, idempotency_key, reserved_usd, status)
    values
        (p_billing_month, p_idempotency_key, p_estimated_usd, 'reserved')
    returning reservation_id into v_id;

    update pies_private.monthly_usage
       set reserved_usd = reserved_usd + p_estimated_usd,
           updated_at = now()
     where billing_month = p_billing_month;

    return v_id;
end;
$$;

create or replace function pies_private.settle_usage(
    p_reservation_id uuid,
    p_actual_usd numeric,
    p_provider_request_id text default null
) returns void
language plpgsql
security definer
set search_path = pg_catalog, pies_private
as $$
declare
    v_res pies_private.usage_reservations%rowtype;
begin
    if p_actual_usd is null or p_actual_usd < 0 then
        raise exception 'actual cost must be non-negative' using errcode = '22023';
    end if;

    select * into v_res
      from pies_private.usage_reservations
     where reservation_id = p_reservation_id
     for update;

    if not found then
        raise exception 'reservation not found' using errcode = 'P0002';
    end if;

    if v_res.status = 'settled' then
        if v_res.actual_usd = p_actual_usd then return; end if;
        raise exception 'settlement replay differs from recorded amount' using errcode = '22023';
    end if;
    if v_res.status <> 'reserved' then
        raise exception 'only reserved usage can be settled' using errcode = '22023';
    end if;

    update pies_private.monthly_usage
       set reserved_usd = reserved_usd - v_res.reserved_usd,
           settled_usd = settled_usd + p_actual_usd,
           updated_at = now()
     where billing_month = v_res.billing_month;

    update pies_private.usage_reservations
       set actual_usd = p_actual_usd,
           status = 'settled',
           provider_request_id = p_provider_request_id,
           updated_at = now()
     where reservation_id = p_reservation_id;
end;
$$;

create or replace function pies_private.mark_usage_uncertain(
    p_reservation_id uuid
) returns void
language plpgsql
security definer
set search_path = pg_catalog, pies_private
as $$
begin
    update pies_private.usage_reservations
       set status = 'uncertain', updated_at = now()
     where reservation_id = p_reservation_id
       and status = 'reserved';
    if not found then
        raise exception 'reservation not found or no longer reserved' using errcode = 'P0002';
    end if;
    -- Deliberately keep reserved_usd unchanged: uncertain provider execution
    -- continues consuming the budget until manually reconciled.
end;
$$;

revoke all on all functions in schema pies_private from public, anon, authenticated;
grant usage on schema pies_private to service_role;
grant execute on function pies_private.reserve_usage(date,text,numeric,numeric) to service_role;
grant execute on function pies_private.settle_usage(uuid,numeric,text) to service_role;
grant execute on function pies_private.mark_usage_uncertain(uuid) to service_role;

-- PostgreSQL grants EXECUTE to PUBLIC on newly created functions by default.
-- Revoke after function creation; then grant only the server-side role.
revoke all on function pies_private.reserve_usage(date,text,numeric,numeric) from public, anon, authenticated;
revoke all on function pies_private.settle_usage(uuid,numeric,text) from public, anon, authenticated;
revoke all on function pies_private.mark_usage_uncertain(uuid) from public, anon, authenticated;

commit;
