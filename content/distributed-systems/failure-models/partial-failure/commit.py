# Lose a COMMIT, or only its answer, between psql and a real PostgreSQL, then ask the database what became of it.
# Needs PostgreSQL 13 or later. Makes a throwaway database in a temporary folder. Run: python3 commit.py
import atexit
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time

os.environ["PATH"] += ":/opt/homebrew/opt/postgresql@17/bin:/usr/lib/postgresql/17/bin"
SQL = """BEGIN;
UPDATE account SET balance = balance - 100 WHERE id = 7;
SELECT 'my number is ' || pg_current_xact_id();
COMMIT;
"""

def psql(port, sql):
    p = subprocess.run(["psql", "-XqAt", "-h", home, "-p", str(port), "-U", "postgres", "-d", "postgres"],
                       input=sql, capture_output=True, text=True, timeout=30)
    return p.stdout, p.stderr

def relay(door, fault, seen, held):          # stands between psql (port 2) and the server (port 1)
    client, _ = door.accept()
    server = socket.socket(socket.AF_UNIX)
    server.connect(f"{home}/.s.PGSQL.1")
    committing = threading.Event()
    def back():                              # answers, from the server to psql
        try:
            while data := server.recv(65536):
                if committing.is_set():
                    seen["answer"] = data
                    if fault == "answer lost":
                        client.shutdown(socket.SHUT_RDWR)
                        return
                client.sendall(data)
        except OSError:
            pass                             # one of the two has hung up
    threading.Thread(target=back, daemon=True).start()
    while data := client.recv(65536):        # requests, from psql to the server
        if data[:1] == b"Q" and data[5:11] == b"COMMIT":
            seen["request"] = data
            committing.set()
            if fault in ("request lost", "request late"):
                client.shutdown(socket.SHUT_RDWR)
                if fault == "request late":
                    held.wait()              # it sits in a queue until somebody has asked
                    server.sendall(data)
                break
        server.sendall(data)
    if fault == "request lost":
        server.shutdown(socket.SHUT_RDWR)    # the server hears that the client is gone

def status(number, port=1):
    out, err = psql(port, f"SELECT pg_xact_status('{number}')")
    return (out or err).strip()

def settled(number):                         # wait until the server has made up its mind, at most 10 s
    end = time.monotonic() + 10
    while (now := status(number)) == "in progress" and time.monotonic() < end:
        time.sleep(0.01)
    return now

def start(folder, port):                     # a server that only this folder's socket reaches
    stop = ["pg_ctl", "-D", f"{home}/{folder}", "-m", "immediate", "stop"]
    atexit.register(subprocess.run, stop, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["pg_ctl", "-D", f"{home}/{folder}", "-w", "-l", f"{home}/{folder}.log", "-o",
                    f"-c listen_addresses='' -k {home} -p {port}", "start"], check=True, stdout=subprocess.DEVNULL)

def begin():                                 # a new database in a temporary folder. Both go at the end
    global home
    if not shutil.which("initdb"):
        sys.exit("PostgreSQL isn't here: initdb was not found")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))    # so that atexit cleans up then too
    home = tempfile.mkdtemp(prefix="pf", dir="/tmp")         # a socket's path has to be short
    atexit.register(shutil.rmtree, home, True)
    subprocess.run(["initdb", "-D", f"{home}/data", "-U", "postgres", "-A", "trust", "-N"], check=True, stdout=subprocess.DEVNULL)
    start("data", 1)
    psql(1, "CREATE TABLE account (id int PRIMARY KEY, balance int); INSERT INTO account VALUES (7, 500), (8, 500);")
    return home

def main():
    for fault in ("none", "request lost", "answer lost", "request late"):
        psql(1, "UPDATE account SET balance = 500 WHERE id = 7")
        seen, held = {}, threading.Event()
        if os.path.exists(f"{home}/.s.PGSQL.2"):
            os.remove(f"{home}/.s.PGSQL.2")
        door = socket.socket(socket.AF_UNIX)
        door.bind(f"{home}/.s.PGSQL.2")
        door.listen()
        t = threading.Thread(target=relay, args=(door, fault, seen, held), daemon=True)
        t.start()
        out, err = psql(2, SQL)
        number = re.search(r"number is (\d+)", out).group(1)
        print(f"--- {fault}")
        if fault == "none":
            print("the request:", seen["request"].hex(" "))
            print("the answer: ", seen["answer"].hex(" "))
        print("psql says:", err.strip() or "(no error)")
        if fault == "request late":
            print(f"status of {number}:", status(number), "(asked at once)")
            held.set()
        t.join(10)
        door.close()
        print(f"status of {number}:", settled(number), "| balance", psql(1, "SELECT balance FROM account WHERE id = 7")[0].strip())

if __name__ == "__main__":
    begin()
    main()
