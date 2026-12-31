# The IPv4 table of the internet: what's in it, and how fast one address is found.
# First save https://thyme.apnic.net/current/data-raw-table as table.txt next to this program. It changes every day: the page used the one of 30 December 2026.
# Run: python3 fulltable.py        or python3 fulltable.py time (needs a C compiler and an Arm processor, 20 s)
import collections
import lzma
import os
import struct
import subprocess
import sys
import tempfile
from ipaddress import IPv4Network

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    places = [os.path.join(HERE, *p) for p in (("table.txt",), ("table.txt.xz",), ("tmp", "table.txt.xz"))]
    path = next((p for p in places if os.path.exists(p)), None)
    if path is None:
        print("table.txt is missing. Save https://thyme.apnic.net/current/data-raw-table under this name next to the program.")
        sys.exit(0)
    routes = set()                                     # lines like 1.0.0.0/24, and behind it the network that announces it
    with (lzma.open if path.endswith(".xz") else open)(path, "rt") as f:
        for line in f:
            if "/" in line:
                block = IPv4Network(line.split()[0])
                routes.add((int(block.network_address), block.prefixlen))
    return sorted(routes)


routes = load()
if sys.argv[1:] == ["time"]:
    sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
    env = dict(os.environ, **({"SDKROOT": sdk} if os.path.isdir(sdk) else {}))
    with tempfile.TemporaryDirectory() as tmp:
        table, program = os.path.join(tmp, "table"), os.path.join(tmp, "lookup")
        with open(table, "wb") as f:
            f.write(b"".join(struct.pack("<II", *r) for r in routes))
        subprocess.run(["cc", "-O2", "-o", program, os.path.join(HERE, "lookup.c")], check=True, env=env)
        sys.exit(subprocess.run([program, table]).returncode)

n = len(routes)
lengths = collections.Counter(length for _, length in routes)
print(f"{n:,} prefixes")
for length, count in sorted(lengths.items()):
    print(f"  /{length:<3} {count:8,} {100 * count / n:5.1f} %")
open_, depth = [], collections.Counter()               # how many prefixes of the table hold this one, itself included
for net, length in routes:
    while open_ and (net ^ open_[-1][0]) >> (32 - open_[-1][1]):
        open_.pop()
    open_.append((net, length))
    depth[len(open_)] += 1
assert sum(depth.values()) == n
print(f"inside no other prefix: {depth[1]:,}, inside at least one: {n - depth[1]:,} = {100 * (n - depth[1]) / n:.1f} %, deepest: {max(depth)} in each other")
