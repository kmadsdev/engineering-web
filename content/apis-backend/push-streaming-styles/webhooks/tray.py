"""Attacks tray.sql: a new shop, a late retry, a full shop, a dead worker, a worker that comes back, and eight workers at once. Run: python3 tray.py"""
from pg import pgbench, sql, start
def reset(): sql("TRUNCATE deliveries RESTART IDENTITY; TRUNCATE lanes; INSERT INTO lanes SELECT n FROM generate_series(1, 20) n;")
def claim(): return sql("SELECT id, endpoint_id, attempts FROM claim();").split("|")
def show(what, seen, expected):
    print(f"{what:62}{seen}"); assert seen == expected, (what, seen, expected)

if __name__ == "__main__":
    start(); reset()
    sql("SELECT add_slip('evt_1', 1); SELECT add_slip('evt_1', 1);")
    show("the same event twice, slips in the tray:", sql("SELECT count(*) FROM deliveries;"), "1")
    slip, shop, attempt = claim()
    sql("SELECT add_slip('evt_2', 99);")
    show("a shop that had no row in lanes yet, its slip goes to shop:", claim()[1], "99")
    sql(f"SELECT finish({slip}, {attempt}, '503', 'failed', '5 min');")
    show("a slip due in 5 minutes is handed out now:", "yes" if claim() != [""] else "no", "no")
    reset(); sql("SELECT add_slip('evt_' || n, 1) FROM generate_series(1, 12) n; SELECT add_slip('evt_x', 2);")
    shops = [claim()[1] if n < 11 else claim()[0] for n in range(12)]
    show("12 slips for shop 1, 1 for shop 2. Twelve claims give shops:", " ".join(shops).strip(), "1 " * 10 + "2")
    reset(); sql("SELECT add_slip('evt_1', 1);"); claim()
    sql("UPDATE deliveries SET lease_until = now() - interval '1 s';")
    show("its worker is dead and the lease is over, claimed at once:", "yes" if claim() != [""] else "no", "no")
    show("after reap(), slips that came back, and lines in use:", sql("SELECT reap(); SELECT open FROM lanes WHERE endpoint_id = 1;").replace("\n", ", "), "1, 0")
    slip, shop, attempt = claim()
    show("claimed again, as attempt:", attempt, "2")
    show("the dead worker wakes up and writes 'no answer', accepted:", {"t": "yes", "f": "no"}[sql("SELECT finish(1, 1, 'no answer', 'failed', '5 s');")], "no")
    reset()
    WORK = """\\set shop random(1, 20)
\\set luck random(1, 10)
SELECT add_slip('evt_' || :client_id || '_' || nextval('n'), :shop);
SELECT coalesce(max(id), 0) AS id, coalesce(max(attempts), 0) AS attempt FROM claim() \\gset
SELECT finish(:id, :attempt, 'x', 'delivered', CASE WHEN :luck > 7 THEN interval '1 ms' END);
"""
    sql("CREATE SEQUENCE n;"); pgbench(WORK, "-c", "8", "-j", "8", "-t", "2000")
    rest = 0
    while sql("SELECT count(*) FROM deliveries WHERE state <> 'delivered';") != "0":
        rest += 1; assert rest < 40
        sql("DO $$ DECLARE s deliveries; BEGIN FOR i IN 1..500 LOOP SELECT * INTO s FROM claim(); EXIT WHEN s.id IS NULL; PERFORM finish(s.id, s.attempts, '200', 'delivered', NULL); END LOOP; END $$;")
    show("8 workers at once, 16,000 slips, delivered:", sql("SELECT count(*) FROM deliveries WHERE state = 'delivered';"), "16000")
    show("lines still in use, and shops that still wait:", sql("SELECT sum(open), count(next_at) FROM lanes;"), "0|0")
