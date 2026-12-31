# The cobbler has 10 steps to do and is called after the third: how many does he finish? Run: python3 cancel.py
# Starts cancel.js with Node and Cancel.java with Java 21 or newer, and leaves out what isn't installed.
import asyncio
import re
import shutil
import subprocess


async def work(called, hears=True):
    steps = 0
    while steps < 10:
        try:
            await asyncio.sleep(0.005)
        except asyncio.CancelledError:
            if hears:
                return steps
        steps += 1
        if steps == 3:
            called.set()                             # whoever called waits for exactly this moment
    return steps


async def python():
    for name, hears in ("task.cancel()", True), ("the same, but the work swallows the exception", False):
        called = asyncio.Event()
        task = asyncio.create_task(work(called, hears))
        await called.wait()
        task.cancel()
        yield "Python", name, await task


def java():
    for place in "/opt/homebrew/opt/openjdk/bin/java", shutil.which("java"):
        if place and shutil.which(place):
            version = subprocess.run([place, "-version"], capture_output=True, text=True).stderr
            found = re.search(r'version "(\d+)', version)
            if found and int(found[1]) >= 21:
                return place


async def main():
    rows = [row async for row in python()]
    for place, file, language in (shutil.which("node"), "cancel.js", "JavaScript"), (java(), "Cancel.java", "Java"):
        if place:
            out = subprocess.run([place, file], capture_output=True, text=True, timeout=30, check=True).stdout
            rows += [(language, *line.rsplit("|", 1)) for line in out.splitlines()]
        else:
            print(language, "isn't installed, its rows are missing")
    for language, name, steps in rows:
        print(f"{language:11} {name:46} {steps:>2} of 10 steps")

if __name__ == "__main__":
    asyncio.run(main())
