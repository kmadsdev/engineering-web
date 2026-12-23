# Orders a second with 1 to 8 processes of one small shop on one PostgreSQL. Run: python3 bench.py   (needs cc and PostgreSQL 17)
import os, shutil, subprocess, tempfile

ROOT = os.environ.get("PGROOT", "/opt/homebrew/opt/postgresql@17")
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")
run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True).stdout.strip()
sql = lambda q: run(f"{ROOT}/bin/psql", "-h", home, "-U", "ada", "-d", "postgres", "-qAtc", q)
SECONDS, ROUNDS = 0.6, 5
if shutil.which("xcrun"):                                               # on a Mac: the SDK that belongs to its cc
    os.environ["SDKROOT"] = run("xcrun", "--sdk", "macosx", "--show-sdk-path")
try:
    run("cc", "-O2", "-I", f"{ROOT}/include", "-I", f"{ROOT}/include/postgresql", "-L", f"{ROOT}/lib", "-L", f"{ROOT}/lib/postgresql", "-o", home + "-bench",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "bench.c"), "-lpq")
    run(f"{ROOT}/bin/initdb", "-D", home, "-U", "ada", "--locale=C", "-E", "UTF8")
    run(f"{ROOT}/bin/pg_ctl", "-D", home, "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home}", "start")
    sql("CREATE TABLE stock (product int PRIMARY KEY, pieces int); INSERT INTO stock SELECT i, 1000000000 FROM generate_series(1, 10000) i;"
        "CREATE TABLE orders (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, product int); CREATE TABLE payments (order_id bigint, cents int)")
    print("orders a second    different products    all product 77    all 77, bank inside")
    ceiling = {}
    for processes in (1, 2, 4, 6, 8):
        cells = []
        for title, same, bank in (("different", 0, 0), ("77", 1, 0), ("bank", 1, 20)):
            rounds = []
            for r in range(ROUNDS + 1):                                 # the first round only warms up
                many = [subprocess.Popen([home + "-bench", f"host={home} user=ada dbname=postgres", str(SECONDS), str(i), str(same), str(bank)],
                                         stdout=subprocess.PIPE, text=True) for i in range(processes)]
                out = [p.communicate()[0].split() for p in many]
                if r: rounds.append((sum(int(o[0]) for o in out), sum(float(o[1]) for o in out), sum(float(o[2]) for o in out)))
            orders, held, idle = sorted(rounds)[ROUNDS // 2]            # the middle one of five
            cells.append(orders / SECONDS)
            ceiling[title] = held / orders, idle / orders
        print(f"{processes} processes {cells[0]:20,.0f} {cells[1]:18,.0f} {cells[2]:18,.0f}")
    for title in ("77", "bank"):
        held, idle = ceiling[title]
        print(f"{title:5} lock held {held:5.1f} ms, so at most {1000 / held:5,.0f} a second. Of this, pauses: {idle:4.1f} ms")
finally:
    subprocess.run([f"{ROOT}/bin/pg_ctl", "-D", home, "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
    if os.path.exists(home + "-bench"):
        os.remove(home + "-bench")
