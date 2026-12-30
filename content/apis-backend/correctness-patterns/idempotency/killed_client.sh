#!/bin/bash
# How long does a dead server process keep its key? Run: bash killed_client.sh SOCKET_DIR
P="psql -h $1 -X -q postgres"; F=$(mktemp -u)
I="INSERT INTO idempotency_record (account_id, key, fingerprint, locked_until, payment_id)
   VALUES ('acct_1', 'k1', '\\x00', now(), 'pay_1') ON CONFLICT DO NOTHING RETURNING state"
case_() { # title, setting of A, what A does after its insert
  echo "$1"; $P -f schema.sql 2>/dev/null; mkfifo "$F"
  $P -o /dev/null < "$F" & A=$!; exec 9> "$F"; echo "$2 BEGIN; $I; $3" >&9; sleep 0.5
  $P -At -c '\timing on' -c "$I" & B=$!; sleep 0.7       # B asks for the same key
  kill -9 $A; exec 9>&-; wait $A $B 2>/dev/null; rm "$F"
}
case_ "A idle in its transaction"                 ""  ""
case_ "A runs a 5 s statement"                    ""  "SELECT pg_sleep(5);"
case_ "same, client_connection_check_interval on" "SET client_connection_check_interval='200ms';" "SELECT pg_sleep(5);"
