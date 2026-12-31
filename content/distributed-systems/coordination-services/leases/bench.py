# bench.py: a read that asks another process first, against a read that looks at the clock.
# Two processes on one machine, joined by a socket pair. Run alone, five times each.
import socket
import subprocess
import sys
from time import monotonic, perf_counter_ns

if sys.argv[1:] == ["echo"]:
    s = socket.socket(fileno=0)
    while s.recv(16):
        s.send(b"still you")
    sys.exit()

balance, until = {7: 120}, monotonic() + 3600
ours, theirs = socket.socketpair()
other = subprocess.Popen([sys.executable, __file__, "echo"], stdin=theirs)
theirs.close()


def ask():
    ours.send(b"still me?")
    ours.recv(16)
    return balance[7]


def lease():
    if monotonic() >= until:
        raise RuntimeError("lease over")
    return balance[7]


for _ in range(2000):
    ask()                                         # wait until the other side is warm
for name, read, n in (("asks first", ask, 20_000), ("has a lease", lease, 500_000)):
    rates, times = [], []
    for _ in range(5):
        begin = perf_counter_ns()
        for _ in range(n):
            read()
        rates.append(n / (perf_counter_ns() - begin) * 1e9)
        for _ in range(20_000):
            a = perf_counter_ns(); read(); times.append(perf_counter_ns() - a)
    times.sort()
    print(f"{name:<12} {min(rates):12,.0f} to {max(rates):12,.0f} reads/s   "
          f"p50 {times[len(times) // 2] / 1000:6.2f} us   p99 {times[len(times) * 99 // 100] / 1000:6.2f} us")
ours.close()
other.wait(5)
