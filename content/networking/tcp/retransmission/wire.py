# The same senders with real time and real UDP packets on 127.0.0.1: every message waits 100 ms and is then sent.
# Run: python3 wire.py             (about 20 seconds)
import contextlib
import heapq
import io
import json
import os
import select
import socket
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1
from step1 import World, play, read
from step3 import LearningSender
from step5 import SackSender
from step6 import RackSender


class RealWorld(World):
    def __init__(self):
        super().__init__()
        self.wire = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.wire.bind(("127.0.0.1", 0))
        self.start, self.names, self.flying = time.monotonic(), {}, 0

    def carry(self, extra, do, *args):
        self.names[do.__name__] = do
        self.flying += 1
        self.at(self.now + step1.ONE_WAY + extra, self.put, json.dumps([do.__name__, *args]).encode())

    def put(self, packet):
        self.wire.sendto(packet, self.wire.getsockname())

    def run(self):
        while self.todo or self.flying:
            now = (time.monotonic() - self.start) * 1000
            pause = min(1000, self.todo[0][0] - now) if self.todo else 1000
            if select.select([self.wire], [], [], max(0, pause) / 1000)[0]:
                name, *args = json.loads(self.wire.recv(2048))
                self.now, self.flying = (time.monotonic() - self.start) * 1000, self.flying - 1
                self.names[name](*args)
            elif self.todo and pause <= 0:
                self.now, _, _, do, args = heapq.heappop(self.todo)
                self.now = (time.monotonic() - self.start) * 1000
                do(*args)
        self.wire.close()


print("lost    noticed by   number 20 there, three runs (ms)   simulated")
for kind, name, trouble in ((LearningSender, "timer", "7"), (SackSender, "SACK", "7"), (LearningSender, "timer", "20"),
                            (RackSender, "probe", "20")):
    with contextlib.redirect_stdout(io.StringIO()):
        real = [play(kind, read(trouble), world=RealWorld())[1].built[20] for _ in range(3)]
        virtual = play(kind, read(trouble))[1].built[20]
    print(f"{trouble:7} {name:10} {min(real):15.0f} to {max(real):.0f} {virtual:20.0f}")
    assert min(real) >= virtual
