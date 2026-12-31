# What PostgreSQL chooses for wal_buffers when nobody does. Needs PostgreSQL 17 or 18, makes a server of its own.
import atexit
import os
import subprocess
import tempfile

BIN = "/opt/homebrew/opt/postgresql@17/bin/"
FOLDER = tempfile.TemporaryDirectory(prefix="pgwal")
DATA = os.path.join(FOLDER.name, "data")
ENV = dict({key: value for key, value in os.environ.items() if not key.startswith("PG")}, LC_ALL="C")


def run(*command):
    return subprocess.run([BIN + command[0], *command[1:]], env=ENV, check=True, capture_output=True, text=True).stdout


def stop():
    subprocess.run([BIN + "pg_ctl", "-D", DATA, "-m", "immediate", "-w", "stop"], env=ENV, capture_output=True)


def ask(question):
    return run("psql", "-h", FOLDER.name, "-p", "54937", "-U", "ada", "-XAtc", question, "postgres").strip()


run("initdb", "-D", DATA, "-U", "ada", "-A", "trust", "--no-sync")
atexit.register(stop)
print("shared_buffers  wal_buffers  1/32 would be")
for shared, megabytes in ("1MB", 1), ("128MB", 128), ("512MB", 512), ("1GB", 1024):
    options = f"-c shared_buffers={shared} -c listen_addresses='' -k {FOLDER.name} -p 54937"
    run("pg_ctl", "-D", DATA, "-w", "-l", os.path.join(FOLDER.name, "log"), "-o", options, "start")
    assert os.path.realpath(ask("SHOW data_directory")) == os.path.realpath(DATA)
    print(f"{ask('SHOW shared_buffers'):>14}{ask('SHOW wal_buffers'):>13}{megabytes * 1024 // 32:>13} kB")
    stop()
