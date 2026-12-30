# 129.90 inside PostgreSQL. Run: python3 pg_money.py (makes its own throwaway database)
import time
import pg
pg.start()
pg.sql("""CREATE TABLE a (n numeric(12,2)); INSERT INTO a VALUES (129.90);
CREATE TABLE m (id int, v money); SET lc_monetary = 'en_US.UTF-8'; INSERT INTO m VALUES (1, '129.90');
CREATE TABLE pay (id text, captured bigint, refunded bigint); INSERT INTO pay VALUES ('pay_3K8D2WQ7', 12990, 0);""")
row = pg.sql("SELECT encode(t_data, 'hex') FROM heap_page_items(get_raw_page('a', 0))")[0][0]
print("numeric 129.90 in the row:", " ".join(row[i:i + 2] for i in range(0, len(row), 2)))
print("rounding     numeric   double precision")
for x in ("2.5", "3.5", "-2.5"):
    n, d = pg.sql(f"SELECT round({x}::numeric), round({x}::float8)")[0]
    print(f"  {x:>5} {n:>12} {d:>18}")
print("the type money, one row, three settings")
for loc in ("en_US", "de_DE", "ja_JP"):
    print(f"  {loc}:", pg.sql(f"SET lc_monetary = '{loc}.UTF-8'; SELECT v FROM m")[0][0])
print("  en_US: 129.90 / 7 =", pg.sql("SET lc_monetary = 'en_US.UTF-8'; SELECT v / 7 FROM m")[0][0])
print("  1.234 read by en_US and de_DE:", *(pg.sql(f"SET lc_monetary = '{l}.UTF-8'; SELECT '1.234'::money")[0][0] for l in ("en_US", "de_DE")), sep="  ")
print("refunds of 64.00 on a payment of 129.90, one after the other")
for _ in range(3):
    got = pg.sql("UPDATE pay SET refunded = refunded + 6400 WHERE id = 'pay_3K8D2WQ7' AND refunded + 6400 <= captured RETURNING refunded")
    print("  refunded:", got[0][0] if got else "no row changed, refused")
# a double becomes a numeric with 15 digits: from ten trillion on, the cents don't fit any more
cast = lambda x: pg.sql(f"SELECT '{x}'::float8::numeric")[0][0]
assert (cast("129.90"), cast("9999999999999.56"), cast("12345678901234.56")) == ("129.9", "9999999999999.56", "12345678901234.6")
assert pg.sql("SELECT round(19.99::float8::numeric * 100), (19.99::float8 * 100)::bigint, trunc(19.99::float8 * 100)")[0] == ["1999", "1999", "1998"]
# two refunds at the same moment, in PostgreSQL's normal mode and in a stricter one
refund = "UPDATE pay SET refunded = refunded + 6500 WHERE id = 'pay_3K8D2WQ7' AND refunded + 6500 <= captured RETURNING refunded;"
for mode in ("READ COMMITTED", "REPEATABLE READ"):
    pg.sql("UPDATE pay SET refunded = 0")
    one, two = pg.Session(), pg.Session()
    for s in (one, two):
        s.ask(f"SET lock_timeout = '10s'; BEGIN ISOLATION LEVEL {mode}; SELECT refunded FROM pay;")
    assert one.ask(refund) == "6500"
    two.send(refund)
    until = time.time() + 5
    while pg.sql(f"SELECT wait_event_type FROM pg_stat_activity WHERE pid = {two.pid}") != [["Lock"]]:
        assert time.time() < until, "the second refund doesn't wait"
        time.sleep(0.02)
    one.ask("COMMIT;")
    got = two.answer()                                  # 6500 + 6500 > 12990, so the second must not pass
    assert got == "" if mode == "READ COMMITTED" else "could not serialize access" in got, (mode, got)
    assert pg.sql("SELECT refunded FROM pay") == [["6500"]]
    if mode == "READ COMMITTED":                         # it changed nothing, and still holds the row's lock
        assert "lock timeout" in pg.sql("SET lock_timeout = '300ms'; UPDATE pay SET refunded = 0", may_fail=True)
    two.ask("ROLLBACK;")
