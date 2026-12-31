# Break it: two servers use the "same" filter, but Python's hash() starts from another seed in each.
import os
import subprocess
import sys

from step2 import Bloom


class Seeded(Bloom):
    def places(self, key):
        return [hash((key, i)) % self.bits for i in range(self.hashes)]


def server(kind, job):
    f = {"hash": Seeded, "blake2b": Bloom}[kind](1_000, 0.01)
    if job == "make":
        for i in range(1_000):
            f.add(f"record {i}")
        print(f.data.hex())
    else:
        f.data = bytearray.fromhex(sys.stdin.read())
        print(sum(f"record {i}" not in f for i in range(1_000)))


def start(kind, job, seed, text=""):
    env = dict(os.environ, PYTHONHASHSEED=seed)
    return subprocess.run([sys.executable, __file__, kind, job], input=text, env=env,
                          capture_output=True, text=True, check=True, timeout=30).stdout


if len(sys.argv) == 3:
    server(*sys.argv[1:])
else:
    for kind in ("hash", "blake2b"):
        made = start(kind, "make", "1")
        for name, seed in (("the same server", "1"), ("another server", "2")):
            print(f"{kind:8} asked by {name:16} {start(kind, 'ask', seed, made).strip():>4} of 1,000 denied")
