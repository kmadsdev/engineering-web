# The trials with PostgreSQL that the page describes: a late write, a sleeper that is ended, and a lock that came after the snapshot.
# It makes a server of its own in a temporary folder and removes it at the end. It needs PostgreSQL's programs.
# Run: python3 pg_trials.py [folder with initdb, pg_ctl and psql]
import atexit, os, shutil, signal, subprocess, sys, tempfile, time

BIN = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(shutil.which("initdb") or "/opt/homebrew/opt/postgresql@17/bin/initdb")
home = tempfile.mkdtemp(prefix="lk", dir="/tmp")                # short, because a socket's path has a limit
env = {**os.environ, "LC_ALL": "C", "PGHOST": home, "PGUSER": "ada", "PGDATABASE": "postgres"}


def tool(name, *args):
    subprocess.run([os.path.join(BIN, name), *args], check=True, env=env, stdout=subprocess.DEVNULL)


def stop():
    subprocess.run([os.path.join(BIN, "pg_ctl"), "-D", home + "/db", "-m", "immediate", "stop"], env=env, capture_output=True)
    shutil.rmtree(home, ignore_errors=True)


def session(sql):
    return subprocess.Popen([os.path.join(BIN, "psql"), "-XqAt", "-v", "VERBOSITY=terse"], env=env, text=True,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT), sql


def run(sql):
    child, sql = session(sql)
    return [line for line in child.communicate(sql, timeout=20)[0].splitlines() if line]


def reset():
    run("UPDATE file SET body = '118 invoices', token = 33;")


atexit.register(stop)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
tool("initdb", "-D", home + "/db", "-U", "ada", "-A", "trust", "--no-sync")
tool("pg_ctl", "-D", home + "/db", "-w", "-l", home + "/log", "-o", f"-c listen_addresses='' -k {home}", "start")
run("CREATE TABLE file (id int PRIMARY KEY, body text, token bigint NOT NULL); INSERT INTO file VALUES (42, '118 invoices', 33);")

run("UPDATE file SET token = 34 WHERE id = 42 AND token <= 34;")
late = run("UPDATE file SET body = 'late', token = 33 WHERE id = 42 AND token <= 33 RETURNING body;")
print("late write with 33 after 34:", late or "0 rows")
assert late == []

reset()
print("the sleeper, 500 ms allowed, 1.2 s asleep:")
for line in run("""SET idle_in_transaction_session_timeout = '500ms';
BEGIN; SELECT 'lock' FROM pg_advisory_xact_lock(42);
\\! sleep 1.2
UPDATE file SET body = 'late' WHERE id = 42; COMMIT;"""):
    if line.startswith("FATAL"):
        print("  ", line)
body = run("SELECT body FROM file;")
print("   in the file:", *body)
assert body == ["118 invoices"]

for level in ("READ COMMITTED", "REPEATABLE READ"):
    reset()
    a, sql = session("BEGIN; SELECT pg_advisory_xact_lock(42);\n\\! sleep 1\nUPDATE file SET body = '119 invoices' WHERE id = 42; COMMIT;")
    a.stdin.write(sql + "\n"); a.stdin.close()
    time.sleep(0.4)                                             # A has the lock, B comes and waits
    b = run(f"BEGIN ISOLATION LEVEL {level}; SELECT 'lock' FROM pg_advisory_xact_lock(42);\n"
            "SELECT 'B reads ' || body FROM file WHERE id = 42;\nUPDATE file SET body = 'B' WHERE id = 42; COMMIT;")
    a.wait(timeout=20)
    print(f"{level}: {'; '.join(b[1:])}; in the file: {run('SELECT body FROM file;')[0]}")
