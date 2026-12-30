#!/bin/bash
# What a claimed key looks like inside PostgreSQL 17. Run: bash inside.sh SOCKET_DIR (a throwaway cluster)
P="psql -h $1 -X -q postgres"; HERE=$(dirname "$0"); K=5f0c7c1e-8d0b-4f0e-9a51-0b6f3f2f6a77
INS="INSERT INTO idempotency_record (account_id, key, fingerprint, locked_until, payment_id)
     VALUES ('acct_5H8T2LWC', '$K', '\\xe34370bd', now() + interval '15 s', 'pay_3K8D2WQ7')"
LOOK="SELECT lp, t_xmin, t_xmax, to_hex(t_infomask) AS infomask, (t_infomask & 256) > 0 AS xmin_committed,
      pg_xact_status(t_xmin::text::xid8) AS xmin_is FROM heap_page_items(get_raw_page('idempotency_record', 0))"
$P -c "CREATE EXTENSION IF NOT EXISTS pageinspect" 2>/dev/null; $P -f "$HERE/schema.sql" 2>/dev/null
$P -o /dev/null -c BEGIN -c "$INS" -c "SELECT pg_sleep(1.5)" -c COMMIT & sleep 0.6
echo "== 1. A has inserted and not committed. What others can read, and what is in the page"
$P -c "SELECT count(*) AS visible_rows FROM idempotency_record" -c "$LOOK"
echo "== the entry in the unique index"
$P -xc "SELECT itemoffset, ctid, itemlen, data FROM bt_page_items('idempotency_record_pkey', 1)"
wait; echo "== 2. A has committed, nobody has read the row"; $P -c "$LOOK"
$P -c "SELECT count(*) AS visible_rows FROM idempotency_record"
echo "== 3. after the first reader"; $P -c "$LOOK"
echo "== 4. the row"; $P -xc "SELECT * FROM idempotency_record"
echo "== 5. 1,000 repeats of a known key: row versions in the table afterwards"
again() { $P -f "$HERE/schema.sql"; $P -c "$INS"; for i in $(seq 1000); do echo "$INS $1;"; done | $P >/dev/null 2>&1
  $P -At -c "SELECT '$2: ' || sum(c) || ' row versions, ' || pg_relation_size('idempotency_record') || ' bytes' FROM generate_series(0,
   pg_relation_size('idempotency_record') / 8192 - 1) b, LATERAL (SELECT count(*) c FROM heap_page_items(get_raw_page('idempotency_record', b::int)) WHERE t_xmin IS NOT NULL)"; }
again "" "plain INSERT, 23505 each time"; again "ON CONFLICT DO NOTHING" "ON CONFLICT DO NOTHING"
echo "== 6. one partition per day: the same key on both sides of midnight"
$P -c "DROP TABLE IF EXISTS byday" -c "CREATE TABLE byday (key text, day date, PRIMARY KEY (key, day)) PARTITION BY RANGE (day)" \
   -c "CREATE TABLE d14 PARTITION OF byday FOR VALUES FROM ('2026-03-14') TO ('2026-03-15')" \
   -c "CREATE TABLE d15 PARTITION OF byday FOR VALUES FROM ('2026-03-15') TO ('2026-03-16')" 2>/dev/null
for d in 14 14 15; do echo "day $d: $(psql -h $1 -X postgres -c "INSERT INTO byday VALUES ('$K', '2026-03-$d') ON CONFLICT DO NOTHING")"; done
echo "== 7. two tabs, two keys, one order"
for k in tab1 tab2; do $P -c "INSERT INTO payment VALUES ('pay_$k', 'acct_5H8T2LWC', 'ord_7Q2M9KX4', 12990, 'EUR', 'pending')" 2>&1; done
