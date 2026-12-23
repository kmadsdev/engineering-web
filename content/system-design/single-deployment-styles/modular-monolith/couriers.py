# Two couriers, one table of notes: nobody takes the note of the other. Run: python3 couriers.py   (needs PostgreSQL 17)
import os, shutil, subprocess, tempfile

ROOT = os.environ.get("PGROOT", "/opt/homebrew/opt/postgresql@17") + "/bin/"
home = tempfile.mkdtemp(prefix="pg", dir="/tmp")
PSQL = [ROOT + "psql", "-h", home, "-U", "ada", "-d", "postgres", "-qAt"]
CLAIM = "SELECT order_no FROM notes WHERE NOT done ORDER BY order_no LIMIT 1 FOR UPDATE SKIP LOCKED;"
sql = lambda text: subprocess.run(PSQL + ["-c", text], check=True, capture_output=True, text=True).stdout.strip()

try:
    subprocess.run([ROOT + "initdb", "-D", home, "-U", "ada", "--locale=C", "-E", "UTF8"], check=True, capture_output=True)
    subprocess.run([ROOT + "pg_ctl", "-D", home, "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home}", "start"], check=True, capture_output=True)
    sql("CREATE TABLE notes (order_no int PRIMARY KEY, done boolean DEFAULT false); INSERT INTO notes VALUES (6001), (6002)")
    print(CLAIM)
    first = subprocess.Popen(PSQL, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    first.stdin.write("BEGIN;\n" + CLAIM + "\n")
    first.stdin.flush()
    print("courier 1 takes", first.stdout.readline().strip(), "and is on its way")
    print("courier 2 takes", sql(CLAIM))
    first.kill()                                        # it dies on the way: no COMMIT, the lock goes
    first.wait()
    while sql(CLAIM) != "6001":                         # until the server has noticed
        pass
    print("courier 1 has died. The next one takes", sql(CLAIM))
finally:
    subprocess.run([ROOT + "pg_ctl", "-D", home, "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(home, ignore_errors=True)
