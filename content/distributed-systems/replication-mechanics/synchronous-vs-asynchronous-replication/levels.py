# Measures what each level of synchronous_commit costs, with two real PostgreSQL servers and a proxy that plays the cable.
# Run it alone: python3 levels.py   (about 45 s, needs PostgreSQL 17. PGBIN names its folder if it isn't found)
import glob, os, statistics, subprocess, sys
from cluster import BIN, Cluster

SCRIPTS = {"insert": "insert into orders(cents) values (7900);", "hot": "update stock set n = n - 1 where shoe = 7;", "empty": "select 1;"}

def bench(c, script, clients, level, count=None, seconds=None, door=None):
    """pgbench with one line per transaction in its log. Returns the times in ms and the commits per second."""
    path = f"{c.dir}/{script}.sql"
    with open(path, "w") as f: f.write(SCRIPTS[script] + "\n")
    for old in glob.glob(c.dir + "/tx*"): os.remove(old)
    much = ["-t", str(count)] if count else ["-T", str(seconds)]
    env = dict(os.environ, PGOPTIONS=f"-c synchronous_commit={level}")
    r = subprocess.run([BIN + "/pgbench", "-n", "-h", "127.0.0.1" if door else c.dir, "-p", str(door or c.port), "-U", "shop", "-f", path, "-c", str(clients),
                        "-j", str(min(clients, 4)), *much, "-l", "--log-prefix", c.dir + "/tx", "postgres"],
                       capture_output=True, text=True, env=env)
    if r.returncode: sys.exit(r.stderr)
    ms = sorted(int(line.split()[2]) / 1000 for p in glob.glob(c.dir + "/tx*") for line in open(p))
    return ms, float(r.stdout.split("tps = ")[1].split()[0])

if __name__ == "__main__":
    quick = "quick" in sys.argv
    # Both servers use the same drive. The follower flushes only as far as the drive's own memory, or they'd stand in each other's way.
    c = Cluster("wal_sync_method=fsync_writethrough\nmax_connections=100", follower="wal_sync_method=open_datasync")
    c.one("create table orders (id bigserial primary key, cents int)")
    c.one("create table stock (shoe int primary key, n int) with (fillfactor = 50)")
    c.one("insert into stock values (7, 1000000)")
    c.set(synchronous_standby_names="f1")
    c.until("select sync_state from pg_stat_replication", "sync")
    print("PostgreSQL", c.one("show server_version").split()[0] + ", wal_sync_method", c.one("show wal_sync_method") + " on the leader, open_datasync on the follower")
    head = f"{'synchronous_commit':<20}{'commits':>8}{'fastest':>10}{'median':>10}{'slowest':>10}  ms"
    row = lambda name, ms: print(f"{name:<20}{len(ms):>8}{ms[0]:>10.2f}{statistics.median(ms):>10.2f}{ms[-1]:>10.2f}")
    c.stop(c.F, "fast")
    print("\nControl: the follower is switched off, one client\n" + head)
    row("local", bench(c, "insert", 1, "local", count=20 if quick else 150)[0])
    c.start(c.F)
    c.until("select count(*) from pg_stat_replication where sync_state = 'sync'", "1")
    for way in (0.6, 90):
        c.one_way.value = way / 2000
        trip = statistics.median(bench(c, "empty", 1, "off", count=20, door=c.pport)[0]) - statistics.median(bench(c, "empty", 1, "off", count=20, door=c.port)[0])
        print(f"\nFollower set to {way} ms away and back (measured {trip:.2f} ms), one client\n" + head)
        for level in ("off", "local", "remote_write", "on", "remote_apply"):
            far = way == 90 and level.startswith(("remote", "on"))
            ms, _ = bench(c, "insert", 1, level, count=(5 if quick else 15) if far else (20 if quick else 150))
            row(level, ms)
    print("\nCommits per second" + " " * 10 + "".join(f"{n:>13}" for n in ("1 client", "8", "32", "32 on 1 row")))
    for name, level, way in (("local", "local", 0.6), ("on, 0.6 ms", "on", 0.6), ("on, 90 ms", "on", 90)):
        c.one_way.value = way / 2000
        cells = [bench(c, s, n, level, seconds=1 if quick else 2)[1] for s, n in (("insert", 1), ("insert", 8), ("insert", 32), ("hot", 32))]
        print(f"{name:<28}" + "".join(f"{v:>13,.0f}" for v in cells))
