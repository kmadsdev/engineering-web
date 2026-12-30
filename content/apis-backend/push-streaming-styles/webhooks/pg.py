"""A throwaway PostgreSQL 17 with tray.sql in it. claim.py and tray.py import it, nobody starts it alone."""
import atexit, os, pathlib, shutil, signal, subprocess, sys, tempfile
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin") + "/"
FOLDER = tempfile.mkdtemp(prefix="wh")
QUIET = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}

def stop():
    subprocess.run([BIN + "pg_ctl", "-D", FOLDER + "/data", "-m", "immediate", "stop"], **QUIET)
    shutil.rmtree(FOLDER, ignore_errors=True)

def start():
    atexit.register(stop); signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    subprocess.run([BIN + "initdb", "-D", FOLDER + "/data", "-U", "ada", "--no-sync", "-E", "UTF8", "--locale=C"], check=True, **QUIET)
    options = f"-c listen_addresses='' -c unix_socket_directories={FOLDER} -c shared_buffers=512MB -c autovacuum=off"
    subprocess.run([BIN + "pg_ctl", "-D", FOLDER + "/data", "-w", "-l", FOLDER + "/log", "-o", options, "start"], check=True, **QUIET)
    sql((pathlib.Path(__file__).resolve().parent / "tray.sql").read_text())

def sql(text):
    done = subprocess.run([BIN + "psql", "-h", FOLDER, "-U", "ada", "-XqAt", "-v", "ON_ERROR_STOP=1", "postgres"], input=text, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()

def pgbench(script, *options):
    path = os.path.join(FOLDER, "script.sql"); pathlib.Path(path).write_text(script)
    done = subprocess.run([BIN + "pgbench", "-h", FOLDER, "-U", "ada", "-n", "-f", path, *options, "postgres"], capture_output=True, text=True, timeout=50)
    assert done.returncode == 0 and "failed transactions: 0 " in done.stdout, done.stdout + done.stderr
    return done.stdout
