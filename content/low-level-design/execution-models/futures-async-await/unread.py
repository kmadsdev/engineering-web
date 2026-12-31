# Who reads a failure that nobody asked for? Run: python3 unread.py      (the rows for Node need Node.js)
import os
import shutil
import subprocess
import sys

PROGRAMS = {
    "nobody reads it": ("orders();", "asyncio.create_task(orders())"),
    "try around both awaits": ("const o = orders(), u = user(); try { await u; await o; } catch { console.log('caught'); }",
                               "o, u = asyncio.create_task(orders()), asyncio.create_task(user())\n    try:\n        await u; await o\n    except OSError: print('caught')"),
    "try around all": ("try { await Promise.all([orders(), user()]); } catch { console.log('caught'); }",
                       "try: await asyncio.gather(orders(), user())\n    except OSError: print('caught')"),
}
JS = """const sleep = ms => new Promise(done => setTimeout(done, ms));
async function orders() { await sleep(20); throw new Error("orders: 503"); }
async function user() { await sleep(60); }
(async () => { %s await sleep(80); console.log("still alive"); })();"""
PY = """import asyncio
async def orders(): await asyncio.sleep(.02); raise OSError("orders: 503")
async def user(): await asyncio.sleep(.06)
async def main():
    %s
    await asyncio.sleep(.08); print("still alive")
asyncio.run(main())"""


def show(name, who, command):
    run = subprocess.run(command, capture_output=True, text=True, timeout=20, env={**os.environ, "NO_COLOR": "1"})
    said = ", ".join(run.stdout.split("\n")[:-1]) or "-"
    noise = [words for words in ("UnhandledPromiseRejectionWarning", "never retrieved", "Error: orders: 503") if words in run.stderr]
    print(f"{name:24} {who:26} {said:20} exit code {run.returncode}   {noise[0] if noise else ''}".rstrip())

node = shutil.which("node")
for name, (js, py) in PROGRAMS.items():
    if node:
        show(name, "Node", [node, "-e", JS % js])
        if name == "nobody reads it":
            show(name, "Node, the old default", [node, "--unhandled-rejections=warn", "-e", JS % js])
    show(name, "Python", [sys.executable, "-c", PY % py])
