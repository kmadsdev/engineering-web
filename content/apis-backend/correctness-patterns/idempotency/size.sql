-- How large the records are on disk. Run: psql -X -q -h SOCKET_DIR -f size.sql postgres   (a throwaway PostgreSQL 17, about a minute)
-- Key of 36 characters, account of 13, fingerprint of 32 bytes, answer of 128 bytes. Rows arrive in the order of created_at, keys are random.
\set ON_ERROR_STOP on
\pset footer off
SET client_min_messages = warning;
\ir schema.sql
ALTER TABLE idempotency_record SET (autovacuum_enabled = off);
CREATE OR REPLACE FUNCTION add_records(first int, last int, finished boolean) RETURNS void LANGUAGE sql AS $$
  INSERT INTO idempotency_record (account_id, key, fingerprint, state, locked_until, payment_id, status_code, response_body, created_at)
  SELECT 'acct_' || upper(substr(md5((i % 12000)::text), 1, 8)), md5('key ' || i)::uuid::text, sha256(i::text::bytea),
         CASE WHEN finished THEN 'done' ELSE 'started' END, t + interval '15 s', 'pay_' || upper(substr(md5(i::text), 1, 8)),
         CASE WHEN finished THEN 201 END, CASE WHEN finished THEN repeat('x', 128) END, t
    FROM generate_series(first, last) i, LATERAL (SELECT timestamptz '2026-03-14' + i * interval '43.2 ms' AS t) c $$;
PREPARE sizes(text) AS SELECT $1 AS "bytes per record", count(*) AS records,
  round(pg_relation_size('idempotency_record') / count(*)::numeric, 1) AS "table",
  round(pg_relation_size('idempotency_record_pkey') / count(*)::numeric, 1) AS "index of keys",
  round(pg_relation_size('idempotency_record_created') / count(*)::numeric, 1) AS "index of dates",
  round(pg_indexes_size('idempotency_record') / count(*)::numeric + pg_relation_size('idempotency_record') / count(*)::numeric, 1) AS total
  FROM idempotency_record;

\o /dev/null
SELECT add_records(1, 1000000, true);
\o
EXECUTE sizes('1. loaded once, finished');

-- 2. as in real life: each record is written twice, and after day 7 the oldest day goes. 100,000 records a day, one VACUUM a day
TRUNCATE idempotency_record;
\o /dev/null
SELECT format('SELECT add_records(%s, %s, false)', d * 100000 + 1, (d + 1) * 100000),
       'UPDATE idempotency_record SET state = ''done'', status_code = 201, response_body = repeat(''x'', 128) WHERE state = ''started''',
       format('DELETE FROM idempotency_record WHERE created_at <= timestamptz ''2026-03-14'' + %s * interval ''43.2 ms''', (d - 6) * 100000),
       'VACUUM idempotency_record'
  FROM generate_series(0, 20) d \gexec
\o
EXECUTE sizes('2. after 21 days of use');
