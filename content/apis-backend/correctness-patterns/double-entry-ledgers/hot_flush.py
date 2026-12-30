"""One, two and four fee rows, with the flush of the log and without it. Run: python3 hot_flush.py (about 45 s)"""
import collections, statistics, threading
import pg

exec((pg.HERE / "hot_account.py").read_text().split("\npg.start(")[0])   # its designs and measure(), without its run
WAITS = "SELECT wait_event FROM pg_stat_activity WHERE query LIKE 'COMMIT%' AND state = 'active' AND wait_event_type IN ('LWLock', 'IO')"


def watch(seen):
    """Asks again and again what the clients at their commit are waiting for."""
    while not done.wait(0.02):
        seen.update(row[0] for row in pg.sql(WAITS))


pg.start("wal_sync_method=fsync_writethrough", "max_wal_size=4GB")
seen, done = collections.Counter(), threading.Event()
print(f"{'flush of the log':<20}{'fee rows':>9}{'payments/s':>12}{'commit, ms':>12}{'against one row':>17}")
for flush in ("on", "off"):                                 # off: only for this test, a crash would destroy the database
    pg.sql(f"ALTER SYSTEM SET fsync = {flush}"), pg.sql("SELECT pg_reload_conf()")
    measure(designs[1][1], 32, 1, "1")                      # warms up, doesn't count
    one = None
    for rows, (_, *design) in zip((1, 2, 4), designs[1:4]):
        rate, commit, _ = (statistics.median(column) for column in zip(*(measure(*design) for _ in range(3))))
        one = one or rate
        print(f"{flush:<20}{rows:>9}{rate:>12.0f}{commit:>12.2f}{rate / one:>17.2f}")
    if flush == "on":                      # once more with two rows, to see what a commit waits for
        watcher = threading.Thread(target=watch, args=(seen,), daemon=True)
        watcher.start(), measure(*designs[2][1:]), done.set(), watcher.join()
print("two rows, flush on, a commit waits for:", ", ".join(f"{e} {n / sum(seen.values()):.0%}" for e, n in seen.most_common(3)))
