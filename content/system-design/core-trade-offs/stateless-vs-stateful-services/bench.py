# What one look into each place costs, without a network. Run: python3 bench.py
import os, socket, sqlite3, statistics, sys, tempfile, threading, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Head
from step2 import Coaster
from step3 import Board

def measure(name, look, inner=50):
    runs = []
    for _ in range(400):
        start = time.perf_counter()
        for _ in range(inner): look()
        runs.append((time.perf_counter() - start) / inner * 1e6)
    print(f"{name:42} {statistics.median(runs):7.2f} µs")

cart = {"glass": 3, "bowl": 1}
head = Head(); a = head.save(None, cart)
coaster = Coaster("garden-key"); b = coaster.save(None, cart)
with tempfile.TemporaryDirectory() as folder:
    board = Board(os.path.join(folder, "board.db"))
    for _ in range(2000): c = board.save(None, cart)
    here, there = socket.socketpair()
    def echo():
        while there.recv(100): there.sendall(b"x" * 100)
    threading.Thread(target=echo, daemon=True).start()
    def trip(): here.sendall(b"x" * 32); here.recv(100)
    measure("head: a dictionary", lambda: head.load(a))
    measure("coaster: check the signature, read JSON", lambda: coaster.load(b))
    measure("board: SQLite in the same process", lambda: board.load(c))
    measure("a question to another thread and back", trip)
    here.close()
