# How long PostgreSQL plans a query with n tables, on a server of its own that is thrown away. python3 plan.py
import os, re, subprocess, tempfile
BIN = next(p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin") if os.path.isdir(p))
ENV = {k: v for k, v in os.environ.items() if not k.startswith("PG")}       # never another server
ENV["LC_ALL"] = "C"
PORT = str(50000 + os.getpid() % 10000)                                     # not 5432, that may be yours
quiet = dict(check=True, env=ENV, stdout=subprocess.DEVNULL)

def query(shape, n, word="from"):
    where = [f"t{i}.a = t{i + 1}.b" if shape == "chain" else f"t0.c{i + 1} = t{i + 1}.id" for i in range(n - 1)]
    if word == "join":
        return "SELECT 1 FROM t0 " + " ".join(f"JOIN t{i + 1} ON {w}" for i, w in enumerate(where))
    return "SELECT 1 FROM " + ", ".join(f"t{i}" for i in range(n)) + " WHERE " + " AND ".join(where)

with tempfile.TemporaryDirectory(dir="/tmp") as d:
    subprocess.run([f"{BIN}/initdb", "-D", d + "/data", "-A", "trust", "-U", "bench"], **quiet)
    try:
        subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-o", f"-c listen_addresses='' -c port={PORT} -k {d} -c jit=off", "-w", "start"], **quiet)
        def psql(*lines):
            return subprocess.run([f"{BIN}/psql", "-X", "-qAt", "-h", d, "-p", PORT, "-U", "bench", "-v", "ON_ERROR_STOP=1", "postgres"], env=ENV,
                                  input=";\n".join(lines) + ";", text=True, capture_output=True, check=True).stdout
        if os.path.realpath(psql("SHOW data_directory").strip()) != os.path.realpath(d + "/data"):
            raise SystemExit("this isn't my own server, nothing was written")
        columns = ", ".join(f"i % {7 + k} AS c{k}" for k in range(1, 14))
        psql(*(f"CREATE TABLE t{t} AS SELECT i AS id, i % 50 AS a, i % 60 AS b, {columns} FROM generate_series(1, 1000) i;"
               f"ALTER TABLE t{t} ADD PRIMARY KEY (id)" for t in range(14)), "VACUUM ANALYZE")
        def times(settings, asked):             # the rows take turns in 5 rounds, the smallest counts
            out = psql(*settings, *(f"EXPLAIN (SUMMARY ON) {q}" for _ in range(5) for q in ["SELECT 1"] + asked))
            found = [float(x) for x in re.findall(r"Planning Time: ([\d.]+) ms", out)]
            assert len(found) == 5 * (len(asked) + 1)
            return [min(found[i::len(asked) + 1]) for i in range(1, len(asked) + 1)]
        print(psql("SHOW server_version").split()[0], *psql("SHOW geqo_threshold", "SHOW from_collapse_limit", "SHOW join_collapse_limit").split())
        sizes = (2, 4, 6, 8, 10, 12, 13)
        chain = times(["SET geqo = off"], [query("chain", n) for n in sizes])
        star = times(["SET geqo = off"], [query("star", n) for n in sizes])
        print("tables  chain: groups  pairs       ms  star: groups   pairs        ms")
        for n, x, y in zip(sizes, chain, star):
            few, many = (n ** 3 - n) // 6, (n - 1) * 2 ** (n - 2)      # ways to split all groups into two
            print(f"{n:6}  {n * (n + 1) // 2:13} {few:6} {x:8.2f}  {2 ** (n - 1) + n - 1:12} {many:7} {y:9.2f}")
        print(f"star against chain, 13 tables: {many / few:.0f} times as many pairs, {star[-1] / chain[-1]:.0f} times as long")
        big = [(x * 1000, y * 1000, n) for n, x, y in zip(sizes, chain, star) if n >= 8]         # microseconds
        pair = [t for x, y, n in big for t in (x / ((n ** 3 - n) // 6), y / ((n - 1) * 2 ** (n - 2)))]
        group = [t for x, y, n in big for t in (x / (n * (n + 1) // 2), y / (2 ** (n - 1) + n - 1))]
        print(f"both shapes, from 8 tables on: {min(pair):.1f} to {max(pair):.1f} us for a pair, {min(group):.1f} to {max(group):.1f} us for a group")
        print("star with 13 tables, with the settings as they come: %.2f ms" % times([], [query("star", 13)])[0])
        print("the same written with JOIN ... ON:                   %.2f ms" % times([], [query("star", 13, "join")])[0])
    finally:
        subprocess.run([f"{BIN}/pg_ctl", "-D", d + "/data", "-m", "immediate", "stop"], env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
