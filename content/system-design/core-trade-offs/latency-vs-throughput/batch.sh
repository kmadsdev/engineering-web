#!/bin/sh
# Commit 1, 25, 100 or 1,000 rows at a time in PostgreSQL 17 on a Mac, with a real drive flush. Run: sh batch.sh
# Makes its own cluster in /tmp with a Unix socket only, and deletes it at the end.
bin=/opt/homebrew/opt/postgresql@17/bin; home=/tmp/pg-ad07-batch
rm -rf "$home"; "$bin/initdb" -D "$home" -U lab -A trust --locale=C >/dev/null
"$bin/pg_ctl" -D "$home" -l "$home/log" -o "-c listen_addresses='' -k $home -c autovacuum=off -c max_wal_size=4GB" -w start >/dev/null
trap '"$bin/pg_ctl" -D "$home" -m fast -w stop >/dev/null; rm -rf "$home"' EXIT
sql() { "$bin/psql" -h "$home" -U lab -d postgres -X -q -At "$@"; }
sql -c "CREATE TABLE stock (sku bigint, warehouse int, qty int, seen timestamptz DEFAULT now(), PRIMARY KEY (sku, warehouse))"
sql <<'S'
CREATE PROCEDURE load(rows int, batch int) LANGUAGE plpgsql AS $$
BEGIN
  FOR i IN 1..rows LOOP
    INSERT INTO stock (sku, warehouse, qty) VALUES (i, 1, i % 100);
    IF i % batch = 0 THEN COMMIT; END IF;
  END LOOP;
END $$;
S
echo "sync method            batch  commits  ms per commit   us per row    rows/s"
run() { # method batch commits
    sql -c "ALTER SYSTEM SET wal_sync_method = $1" -c "SELECT pg_reload_conf()" >/dev/null; sleep 0.2
    sql -c "TRUNCATE stock" -c "CHECKPOINT" -c "CALL load($2, $2)" -c "TRUNCATE stock"
    ms=$(sql -c '\timing on' -c "CALL load($2 * $3, $2)" | sed -n 's/^Time: \([0-9.]*\) ms.*/\1/p')
    echo "$1 $2 $3 $ms" | awk '{printf "%-20s %7d %8d %14.3f %12.1f %9.0f\n", $1, $2, $3, $4/$3, 1000*$4/$2/$3, 1000*$2*$3/$4}'
}
for m in fsync_writethrough open_datasync; do
    run $m 1 400; run $m 25 400; run $m 100 400; run $m 1000 200
done
