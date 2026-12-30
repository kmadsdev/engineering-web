#!/bin/bash
# Two sessions insert the same key. Run: bash race.sh SOCKET_DIR (a throwaway PostgreSQL 17)
S=$1; Q="psql -h $S -X -q postgres"; V="psql -h $S -X postgres"
INS="INSERT INTO idempotency_record (account_id, key, fingerprint, locked_until, payment_id)
     VALUES ('acct_1', 'k1', '\\x00', now() + interval '15 s', 'pay_1')
     ON CONFLICT DO NOTHING RETURNING state, attempt"
race() { # title, end of A, isolation of B, extra statement of B
  echo; echo "=== $1"
  $Q -f schema.sql 2>/dev/null
  $Q -o /dev/null -c "BEGIN" -c "$INS" -c "SELECT pg_sleep(2)" \
     -c "UPDATE idempotency_record SET state='done', status_code=201, response_body='pay_1'" -c "$2" &
  A=$!; sleep 0.5
  $V -v VERBOSITY=verbose -c '\timing on' -c "SET application_name='B'" -c "BEGIN ISOLATION LEVEL $3" \
     -c "$4" -c "$INS" -c "SELECT state, attempt, status_code, response_body FROM idempotency_record" \
     -c "COMMIT" > /tmp/race-b.txt 2>&1 &
  B=$!; sleep 0.7
  [ "$5" = look ] && $V -c "SELECT state, wait_event_type, wait_event, pg_blocking_pids(pid) = ARRAY(
      SELECT pid FROM pg_stat_activity WHERE query LIKE 'SELECT pg_sleep%') AS blocked_by_a
      FROM pg_stat_activity WHERE application_name='B'" -c "SELECT locktype, mode, granted, count(*)
      FROM pg_locks WHERE locktype='transactionid' GROUP BY 1,2,3 ORDER BY granted DESC"
  [ "$5" = kill ] && kill -9 $A && echo "A killed with SIGKILL 1.2 s after its insert"
  wait $A $B 2>/dev/null; grep -v -e LOCATION -e '^$' /tmp/race-b.txt
}
race "1. A commits"                        COMMIT   "READ COMMITTED"  "SELECT 1 WHERE false" look
race "2. A rolls back"                     ROLLBACK "READ COMMITTED"  "SELECT 1 WHERE false"
race "3. A's process is killed"            COMMIT   "READ COMMITTED"  "SELECT 1 WHERE false" kill
race "4. A commits, B in REPEATABLE READ"  COMMIT   "REPEATABLE READ" "SELECT 1 WHERE false"
race "5. B waits at most 300 ms"           COMMIT   "READ COMMITTED"  "SET LOCAL lock_timeout='300ms'"
echo; echo "=== 6. Insert and select in one statement, A commits"
$Q -f schema.sql
$Q -o /dev/null -c "BEGIN" -c "$INS" -c "SELECT pg_sleep(1)" -c "COMMIT" & sleep 0.4
$V -c "WITH ins AS ($INS) SELECT 'mine' AS who, state FROM ins
       UNION ALL SELECT 'theirs', state FROM idempotency_record WHERE key = 'k1'"; wait
echo "=== 7. Worker 1 sleeps through its lease, worker 2 takes over"
$Q -f schema.sql; $V -c "$INS"
$V -c "UPDATE idempotency_record SET locked_until = now() - interval '1 s'" >/dev/null
T="UPDATE idempotency_record SET attempt = attempt + 1, locked_until = now() + interval '15 s'
   WHERE account_id='acct_1' AND key='k1' AND state='started' AND locked_until < now() RETURNING attempt"
echo "-- workers 2 and 3 try to take over"; $V -c "$T"; $V -c "$T"
F="UPDATE idempotency_record SET state='done', status_code=201, response_body='pay_1'
   WHERE account_id='acct_1' AND key='k1' AND state='started' AND attempt ="
echo "-- worker 1 wakes up with attempt 1, then worker 2 finishes with attempt 2"
$V -c "$F 1"; $V -c "$F 2"
