"""A throwaway PostgreSQL 17 for the programs of this page. They import it, nobody starts it alone."""
import atexit, os, pathlib, shutil, signal, subprocess, sys, tempfile

BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin") + "/"
HERE = pathlib.Path(__file__).resolve().parent
FOLDER = tempfile.mkdtemp(prefix="pg")                      # the server's files and its socket, nothing else of this computer
assert len(FOLDER) < 89, "a socket path may have 103 characters: set TMPDIR to a shorter folder"


def start(*settings):
    """Creates an empty database server without a network port and loads schema.sql."""
    atexit.register(stop)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))   # stopped early: the server ends too
    quiet = {"check": True, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    subprocess.run([BIN + "initdb", "-D", FOLDER + "/data", "-U", "ada", "--no-sync", "-E", "UTF8", "--locale=C"], **quiet)
    options = " ".join(f"-c {s}" for s in ("listen_addresses=''", f"unix_socket_directories={FOLDER}", *settings))
    subprocess.run([BIN + "pg_ctl", "-D", FOLDER + "/data", "-w", "-l", FOLDER + "/log", "-o", options, "start"], **quiet)
    sql((HERE / "schema.sql").read_text())


def stop():
    subprocess.run([BIN + "pg_ctl", "-D", FOLDER + "/data", "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(FOLDER, ignore_errors=True)


def sql(text, may_fail=False):
    """Runs SQL in a new session. Returns the rows as lists of text, or the first line of the error."""
    call = [BIN + "psql", "-h", FOLDER, "-U", "ada", "-X", "-q", "-At", "-F", "\t", "-v", "ON_ERROR_STOP=1", "postgres"]
    done = subprocess.run(call, input=text, capture_output=True, text=True)
    errors = [line for line in done.stderr.splitlines() if "ERROR" in line]
    if errors and may_fail:
        return errors[0][errors[0].index("ERROR"):]
    assert not errors, errors[0]
    return [line.split("\t") for line in done.stdout.splitlines()]


def pgbench(script, *options):
    """Runs a pgbench script and returns what pgbench prints."""
    path = tempfile.mktemp(dir=FOLDER)
    pathlib.Path(path).write_text(script)
    call = [BIN + "pgbench", "-h", FOLDER, "-U", "ada", "-n", "-f", path, *options, "postgres"]
    return subprocess.run(call, capture_output=True, text=True).stdout


class Session:
    """One connection that stays open, so that two of them can take turns."""
    def __init__(self):
        call = [BIN + "psql", "-h", FOLDER, "-U", "ada", "-X", "-q", "-At", "postgres"]
        self.process = subprocess.Popen(call, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.pid = self.ask("SELECT pg_backend_pid();")

    def send(self, text):
        self.process.stdin.write(text + "\n\\echo done\n")
        self.process.stdin.flush()

    def answer(self):
        lines = iter(self.process.stdout.readline, "done\n")
        return " ".join(line.strip() for line in lines)

    def ask(self, text):
        self.send(text)
        return self.answer()
