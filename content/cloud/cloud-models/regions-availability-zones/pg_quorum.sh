#!/bin/bash
# One leader and three copies in PostgreSQL 17, all on this computer: b and c stand for zones B and C, r2 for the second region.
# Run: bash pg_quorum.sh   (needs PostgreSQL 17, listens only on a socket in its own folder, removes everything at the end)
export PATH=/opt/homebrew/opt/postgresql@17/bin:$PATH LC_ALL=C
D=$(mktemp -d /tmp/pg-nw13.XXXX); cd "$D" || exit 1
trap 'for n in r2 c b a; do pg_ctl -D "$D/$n" -m immediate stop >/dev/null 2>&1; done; rm -rf "$D"' EXIT
q() { psql -h "$D" -p 7001 -U postgres "$@" postgres; }
initdb -D a -U postgres >/dev/null
pg_ctl -D a -l a.log -o "-p 7001 -k $D -c listen_addresses=''" -w start >/dev/null
port=7002
for n in b c r2; do
  pg_basebackup -h "$D" -p 7001 -U postgres -D $n -R -d "application_name=$n" >/dev/null
  pg_ctl -D $n -l $n.log -o "-p $port -k $D -c listen_addresses=''" -w start >/dev/null; port=$((port+1))
done
q -qc "ALTER SYSTEM SET synchronous_standby_names = 'ANY 1 (b, c)'" -c "SELECT pg_reload_conf()" >/dev/null
sleep 1
q -qc "CREATE TABLE orders (id int PRIMARY KEY, seat text)" -c "INSERT INTO orders VALUES (7731, 'F12')"
sleep 1
echo "--- 1. who has to answer"
q -c "SELECT application_name, state, sync_state, sent_lsn, flush_lsn FROM pg_stat_replication ORDER BY 1"
echo "--- 1b. r2 stops reading, and the leader writes 20 MB"
w=$(psql -h "$D" -p 7004 -U postgres -Atc "SELECT pid FROM pg_stat_wal_receiver" postgres); kill -STOP "$w"
q -qc "CREATE TABLE sales AS SELECT i, repeat('x', 100) AS t FROM generate_series(1, 150000) i"
sleep 1
q -c "SELECT application_name, sync_state, pg_wal_lsn_diff(sent_lsn, flush_lsn) AS on_the_way, pg_wal_lsn_diff(pg_current_wal_lsn(), flush_lsn) AS would_be_lost FROM pg_stat_replication ORDER BY 1"
kill -CONT "$w"; sleep 1
echo "--- 2. zone C is gone, order 7732"
pg_ctl -D c -m immediate stop >/dev/null
q -c "INSERT INTO orders VALUES (7732, 'F13')"
echo "--- 3. zone B is gone too, order 7733 waits"
pg_ctl -D b -m immediate stop >/dev/null; sleep 1
q -c "INSERT INTO orders VALUES (7733, 'F14')" >w.txt 2>&1 &
sleep 3
q -c "SELECT pid <> 0 AS alive, wait_event_type, wait_event, left(query, 26) AS query FROM pg_stat_activity WHERE wait_event = 'SyncRep'"
echo "--- 4. somebody loses patience and cancels it"
q -qAtc "SELECT pg_cancel_backend(pid) FROM pg_stat_activity WHERE wait_event = 'SyncRep'" >/dev/null
sleep 1; cat w.txt
q -c "SELECT * FROM orders ORDER BY id"
