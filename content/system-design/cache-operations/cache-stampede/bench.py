# One slow query, asked by 1 to 128 connections at once, on a real PostgreSQL 17. Run: python3 bench.py
# Makes its own throwaway cluster in a temporary folder and removes it.
import os, re, subprocess, tempfile, time
BIN = next(p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p))
Q = "SELECT product_id, sum(quantity) FROM order_line GROUP BY product_id ORDER BY 2 DESC LIMIT 10;"
def run(*a, **k): return subprocess.run([f"{BIN}/{a[0]}", *a[1:]], check=True, capture_output=True, text=True, **k).stdout
with tempfile.TemporaryDirectory(dir="/tmp") as d:
    run("initdb", "-D", d + "/data", "-A", "trust", "-U", "bench")
    opts = f"-c listen_addresses='' -k {d} -c max_connections=140 -c shared_buffers=512MB -c max_parallel_workers_per_gather=0 -c jit=off -c fsync=off"
    subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-o", opts, "-w", "start"], check=True, stdout=subprocess.DEVNULL)
    try:
        at = ("-h", d, "-U", "bench")
        run("psql", *at, "-c", "CREATE TABLE order_line AS SELECT (i::bigint * 7919 % 20000)::int AS product_id, 1 + i % 3 AS quantity FROM generate_series(1, 600000) i", "-c", "VACUUM ANALYZE order_line", "postgres")
        open(d + "/q.sql", "w").write(Q)
        print("connections  one query takes  queries/s")
        for c in (1, 4, 8, 16, 32, 64, 128):
            p = subprocess.Popen([f"{BIN}/pgbench", *at, "-n", "-c", str(c), "-j", "4", "-T", "4", "-f", d + "/q.sql", "postgres"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
            if c == 64:
                time.sleep(2); seen = run("psql", *at, "-c", "SELECT count(*), left(query, 44) AS query FROM pg_stat_activity WHERE state = 'active' AND pid <> pg_backend_pid() GROUP BY 2 ORDER BY 1 DESC LIMIT 1", "postgres")
            o = p.communicate()[0]
            wait, rate = (float(re.search(name + r" = ([\d.]+)", o)[1]) for name in ("latency average", "tps"))
            print(f"{c:11}  {wait:12.0f} ms  {rate:9.0f}")
        print("\nWhat the database shows at 64 connections:\n" + seen.rstrip())
    finally: subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL)
