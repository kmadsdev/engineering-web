"""One card in drawer 5. Its port changes to each of 5433 to 5440. Who finds it again? Run: python3 questions.py"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "build"))
from java import find_java  # noqa: E402
from step1 import Drawers, Endpoint  # noqa: E402

PORTS = range(5433, 5441)


def toy(port):
    pools, key = Drawers(), Endpoint("db1", 5432)
    pools.put(key, "pool")
    key.port = port
    walked = [value for drawer in pools.drawers for card, value in drawer if card == key]
    return (hash(key) % 8, pools.get(key) is not None, pools.get(Endpoint("db1", port)) is not None,
            pools.get(Endpoint("db1", 5432)) is not None, walked == ["pool"])


def real(port):
    key = Endpoint("db1", 5432)
    pools = {key: "pool"}
    key.port = port
    return (hash(key) % 8, key in pools, Endpoint("db1", port) in pools, Endpoint("db1", 5432) in pools,
            [v for k, v in pools.items() if k == key] == ["pool"])


def other(command):                        # Questions.java and questions.js print the same five columns
    if not command[0] or not shutil.which(command[0]):
        return None
    out = subprocess.run(command, capture_output=True, text=True, check=True, timeout=50, cwd=HERE).stdout
    return [tuple(int(x) for x in line.split()) for line in out.splitlines()]


def line(name, rows):
    if rows is None:
        print(f"{name:<24} not installed here")
        return
    print(f"{name:<24}" + "".join(f"{sum(r[i] for r in rows):>10} of 8" for i in range(1, 5)))


mine = [toy(p) for p in PORTS]
print("new port   opens drawer   changed key   equal new key")
for port, row in zip(PORTS, mine):
    print(f"{port}       {row[0]}              {'found' if row[1] else '-':<13} {'found' if row[2] else '-'}")
assert sorted(r[0] for r in mine) == list(range(8))
print(f"\n{'found':<24}{'changed key':>15}{'equal new key':>15}{'old words':>15}{'walking':>15}")
line("the 8 drawers of step 1", mine)
line("Python's dict", [real(p) for p in PORTS])
line("Java's HashMap", other([find_java(), "Questions.java"]))
line("JavaScript's Map", other(["node", "questions.js"]))
