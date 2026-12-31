# Accounts in CPython: size of one object, and memory of a process with a million of them.
# python3 account.py
import os, resource, sys
from array import array

class Plain:
    def __init__(self, id, balance):
        self.id, self.balance, self.currency, self.status = id, balance, 978, 1

class Slotted:
    __slots__ = ("id", "balance", "currency", "status")
    __init__ = Plain.__init__

def with_dict(id, balance):
    a = Plain(id, balance)
    a.__dict__                          # asking for the dict is enough to create it
    return a

def fill(make):
    kept = [None] * N                   # one pointer of 8 bytes per account
    for i in range(N):
        kept[i] = make(i + 1000, i + 1000)
    return kept

def columns():
    return [array("q", [1000]) * N, array("q", [1000]) * N, array("i", [978]) * N, array("b", [1]) * N]

def peak(build):                        # each case in its own process
    r, w = os.pipe()
    if os.fork() == 0:
        kept = build()
        os.write(w, str(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss).encode())
        os._exit(0)
    os.wait()
    return int(os.read(r, 50))

N = 1_000_000
print("Python", sys.version.split()[0], " getsizeof: Slotted", sys.getsizeof(Slotted(1001, 10000)), " int", sys.getsizeof(10000))
empty = peak(lambda: None)
for name, build in (("Slotted", lambda: fill(Slotted)), ("Plain", lambda: fill(Plain)),
                    ("Plain, __dict__ read", lambda: fill(with_dict)), ("four arrays", columns)):
    print(f"{name:21}{(peak(build) - empty) / N:6.1f} bytes per account")
