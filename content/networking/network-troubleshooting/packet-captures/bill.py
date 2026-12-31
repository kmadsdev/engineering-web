# Explains every millisecond of the download from the client's file, and prints the steps of the slow motion.
# Run: python3 bill.py             or python3 bill.py steps
import os
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import *

with tempfile.TemporaryDirectory() as folder:
    server, client = ([((t - START * 10**6) / 1000, parse(f)) for t, f, _ in read(name)] for name in both(folder, download()))


def when(book, test, last=False):
    times = [t for t, p in book if test(p)]
    return times[-1 if last else 0]


def piece(n):
    return lambda p: p["source"] == 80 and p["length"] and p["seq"] == S0 + 1 + SIZE * (n - 1)


if "steps" in sys.argv:
    for n in (1, 11, 12, 13, 15, 31, 34, 40):
        out = " and ".join(f"{t:.2f}" for t, p in server if piece(n)(p))
        come = " and ".join(f"{t:.2f}" for t, p in client if piece(n)(p))
        print(f"piece {n:2}: at the server {out}, at the client {come}")
    receipts = [t for t, p in client if p["source"] != 80 and p["ack"] == S0 + 1 + SIZE * 11]
    print(f"{len(receipts)} receipts say 'still waiting for 12', from {receipts[0]:.2f} to {receipts[-1]:.2f} ms")
else:
    marks = [("connect: first packet to its answer", when(client, lambda p: p["flags"] == 0x12)),
             ("network: request to its receipt", when(client, lambda p: p["source"] == 80 and p["flags"] == 0x10 and not p["length"])),
             ("server: receipt to the first piece", when(client, piece(1))),
             ("waiting for permission to send, twice", when(client, piece(32))),
             ("repeat of piece 31", when(client, piece(31)))]
    before = 0
    for name, time in marks:
        print(f"{name:40}{time - before:7.1f} ms, until {time:7.1f}")
        before = time
    assert round(before) == 200 + 200 + 120 + 400 + 200
