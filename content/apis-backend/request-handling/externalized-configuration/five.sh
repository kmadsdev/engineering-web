#!/bin/bash
# What does a bare 5 mean? And does a started process see a changed variable? Run: bash five.sh (PostgreSQL 17, Java 26, sqlite3)
PG=/opt/homebrew/opt/postgresql@17/bin; D=$(mktemp -d /tmp/five.XXXX)
$PG/initdb -D "$D" >/dev/null 2>&1
printf '%s\n' "listen_addresses = ''" "unix_socket_directories = '$D'" 'statement_timeout = 5' 'authentication_timeout = 5' >> "$D/postgresql.conf"
$PG/pg_ctl -w -D "$D" -l "$D/log" start >/dev/null
q() { $PG/psql -h "$D" postgres -At -F ' | ' "$@" 2>&1; }
echo '-- the same 5 twice in postgresql.conf, and where each value comes from'
q -c "select name, setting, unit, source, sourceline is not null as line_known from pg_settings where name in ('statement_timeout','authentication_timeout')"
echo '-- a query of 12 ms'; q -c 'select pg_sleep(0.012)'
echo '-- the same query with 5s'; q -c "set statement_timeout = '5s'" -c "select 'ok' from pg_sleep(0.012)"
echo '-- how many time settings have which unit'; q -c "select unit, count(*) from pg_settings where unit in ('ms','s','min') group by 1 order by 2 desc"
echo '-- all settings, and when a change takes effect'; q -c 'select count(*) from pg_settings' -c 'select context, count(*) from pg_settings group by 1 order by 2 desc'
$PG/pg_ctl -D "$D" stop -m fast >/dev/null; rm -rf "$D"
cat > /tmp/Five.java <<'J'
class Five { public static void main(String[] a) { try { java.time.Duration.parse("5"); } catch (Exception e) { System.out.println("Java Duration.parse: " + e.getMessage()); } } }
J
/opt/homebrew/opt/openjdk@26/bin/java /tmp/Five.java; echo "SQLite busy_timeout: $(sqlite3 :memory: 'pragma busy_timeout=5') (ms)"
echo '-- a child started with LIMIT=5s, then the parent changes its own LIMIT'
export LIMIT=5s; /bin/sh -c 'sleep 0.3; echo "child sees $LIMIT"' & export LIMIT=800ms; echo "parent has $LIMIT"; wait
