# What a look costs when it writes. PostgreSQL 17 with pgbench, in a throwaway cluster. Run: python3 views_lab.py
import atexit, os, re, shutil, signal, subprocess, sys, tempfile
BIN = "/opt/homebrew/opt/postgresql@17/bin/"
folder = tempfile.mkdtemp(prefix="g17", dir="/tmp"); data = folder + "/d"      # a short path: sockets allow 103 bytes
def run(*a): return subprocess.run([BIN + a[0], *a[1:]], capture_output=True, text=True, timeout=50)
def stop(*_): run("pg_ctl", "-D", data, "-m", "immediate", "stop"); shutil.rmtree(folder, ignore_errors=True)
atexit.register(stop); signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
run("initdb", "-D", data, "-A", "trust", "-U", "ida")
# fsync_writethrough: on a Mac the default doesn't wait until the drive has really stored the data
subprocess.run([BIN + "pg_ctl", "-D", data, "-w", "-l", folder + "/log", "-o",
                f"-c listen_addresses='' -k {folder} -c wal_sync_method=fsync_writethrough", "start"], stdout=subprocess.DEVNULL, timeout=50)
def sql(text): return run("psql", "-h", folder, "-U", "ida", "-qAt", "-c", text, "postgres").stdout.strip()
sql("create table lot (n int primary key, title text, views int not null default 0) with (fillfactor = 50); "
    "insert into lot select g, 'piece ' || g from generate_series(1, 212) g")
read = "select title from lot where n = %s;\n"; write = "update lot set views = views + 1 where n = %s;\n"
WAYS = {"only reads": read % 212, "counts on lot 212": read % 212 + write % 212,
        "counts on any lot": "\\set n random(1, 212)\n" + read % ":n" + write % ":n"}
print("PostgreSQL", sql("show server_version").split()[0], "| each commit waits for the drive | looks per second")
print(f"{'visitors at once':<20}" + "".join(f"{c:>9}" for c in (1, 2, 4, 8, 16)))
best = {}
for name, script in WAYS.items():
    file = folder + "/look.sql"; open(file, "w").write(script); row = []
    for clients in (1, 2, 4, 8, 16):
        out = run("pgbench", "-n", "-h", folder, "-U", "ida", "-M", "prepared", "-c", str(clients), "-j", str(min(clients, 4)),
                  "-T", "2", "-f", file, "postgres").stdout
        row.append(float(re.search(r"tps = ([\d.]+)", out).group(1)))
    best[name] = max(row); print(f"{name:<20}" + "".join(f"{v:>9,.0f}" for v in row), flush=True)
hot = best["counts on lot 212"]
print(f"lot 212: at best {hot:,.0f} looks/s = {1000 / hot:.1f} ms each, one after the other. The peak of 1,200/s needs {1200 / hot:.1f} times that")
assert 3 * hot < best["counts on any lot"] < best["only reads"] / 10
