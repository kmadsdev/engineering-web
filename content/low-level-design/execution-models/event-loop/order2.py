# The order of things in three loops: Node.js, Python's asyncio, and the loop of build/. Run: python3 order2.py
import asyncio
import os
import shutil
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "build"))
from step2 import TimerLoop

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
MODULE = """const seen = ["the code itself"];
process.nextTick(() => seen.push("nextTick"));
Promise.resolve().then(() => seen.push("promise"));
setTimeout(() => console.log(seen.join(" > ")), 20);
"""


def run(*command):
    return subprocess.run([node, *command], capture_output=True, text=True, timeout=20, check=True).stdout.strip()


print(run(os.path.join(here, "order2.js")))
with tempfile.TemporaryDirectory() as folder:
    for name, text in ("without", MODULE), ("with", MODULE + "await 0;\n"):
        path = os.path.join(folder, name + ".mjs")
        with open(path, "w") as file:
            file.write(text)
        print(f"Node, an ES module {name} await at its top level: {run(path)}")


def ask(soon, later, seen):
    later(0, seen.append, "timer of 0")
    soon(seen.append, "soon")
    seen.append("the code itself")


async def python():
    loop, seen = asyncio.get_running_loop(), []
    loop.call_soon(ask, loop.call_soon, loop.call_later, seen)
    await asyncio.sleep(0.02)
    print("asyncio, in a callback:", " > ".join(seen))
    ready, seen = loop.create_future(), []
    ready.set_result(None)
    loop.call_soon(seen.append, "somebody else")
    await ready
    seen.append("on after a ready result")
    await asyncio.sleep(0)
    seen.append("on after sleep(0)")
    print("asyncio, await:", " > ".join(seen))

asyncio.run(python())
own, seen = TimerLoop(), []
own.soon(ask, own.soon, own.later, seen)
own.run()
print("the loop of build/, in a callback:", " > ".join(seen))
