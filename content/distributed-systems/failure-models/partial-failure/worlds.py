# Two real processes: a client with a limit of 1 s, and a server that debits account 7 in a SQLite file.
# The server is killed, frozen or cut off at a chosen point. What does the client see, and what does the ledger say?
# Run: python3 worlds.py   (about 9 seconds, macOS or Linux)
import atexit
import os
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time

LIMIT = 1.0
WORLDS = [("all is well", "none"), ("request lost", "lost"), ("killed before the work", "kill-before"),
          ("killed after the work", "kill-after"), ("frozen before the work", "stop-before"),
          ("frozen after the work", "stop-after")]

def serve(path, fault):
    db = sqlite3.connect(path)
    door = socket.create_server(("127.0.0.1", 0))
    print(door.getsockname()[1], flush=True)         # tell the client the port
    road, _ = door.accept()
    number = int(road.recv(100).split()[1])          # b"debit 17 7 100.00\n"
    if fault == "lost":
        time.sleep(3)                                # plays the network: the request is gone, nobody works
        return
    me = os.getpid()
    if fault.endswith("before"):
        os.kill(me, signal.SIGKILL if fault.startswith("kill") else signal.SIGSTOP)
    with db:                                         # number and debit in one transaction
        db.execute("INSERT INTO done VALUES (?)", (number,))
        db.execute("UPDATE account SET cents = cents - 10000 WHERE id = 7")
    if fault.endswith("after"):
        os.kill(me, signal.SIGKILL if fault.startswith("kill") else signal.SIGSTOP)
    try:
        road.sendall(b"done 17\n")
    except OSError:
        pass                                         # the client has left

def call(port):
    start = time.monotonic()
    with socket.create_connection(("127.0.0.1", port), timeout=LIMIT) as road:
        road.sendall(b"debit 17 7 100.00\n")
        try:
            answer = road.recv(100)
            saw = answer.decode().strip() if answer else "connection closed"
        except socket.timeout:
            saw = "nothing"
        except ConnectionResetError:
            saw = "connection reset"
    return saw, (time.monotonic() - start) * 1000

def balance(path):
    db = sqlite3.connect(path)
    cents = db.execute("SELECT cents FROM account WHERE id = 7").fetchone()[0]
    db.close()
    return cents / 100

def main():
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))    # so that atexit ends a frozen server too
    print(f"{'world':25}{'the client sees':20}{'after':>9}   {'ledger then':>11}  {'later':>6}")
    with tempfile.TemporaryDirectory() as folder:
        for name, fault in WORLDS:
            path = os.path.join(folder, fault + ".db")
            db = sqlite3.connect(path)
            db.executescript("CREATE TABLE account (id INTEGER PRIMARY KEY, cents INTEGER);"
                             "CREATE TABLE done (number INTEGER PRIMARY KEY); INSERT INTO account VALUES (7, 50000);")
            db.close()
            server = subprocess.Popen([sys.executable, __file__, "serve", path, fault], stdout=subprocess.PIPE, text=True)
            atexit.register(server.kill)
            port = int(server.stdout.readline())
            saw, ms = call(port)
            then = balance(path)
            if fault.startswith("stop"):
                time.sleep(0.3)                      # at 1,300 ms the frozen server goes on
                server.send_signal(signal.SIGCONT)
            server.wait(timeout=10)
            print(f"{name:25}{saw:20}{ms:6,.0f} ms   {then:11.2f}  {balance(path):6.2f}", flush=True)

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]:
        serve(*sys.argv[2:4])
    else:
        main()
