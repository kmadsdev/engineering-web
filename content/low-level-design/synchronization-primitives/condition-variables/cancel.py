"""A notify hits a task that's canceled at the same moment. Run: python3 cancel.py, or python3 cancel.py all"""
import asyncio, os, platform, subprocess, sys

async def afternoon():
    bell, eggs, ate = asyncio.Condition(), [], []
    async def child(name):
        async with bell:
            while not eggs:
                await bell.wait()
            eggs.pop()
            ate.append(name)
    minh, linh = asyncio.ensure_future(child("Minh")), asyncio.ensure_future(child("Linh"))
    while len(bell._waiters) < 2:
        await asyncio.sleep(0)
    async with bell:                           # Grandpa
        eggs.append("egg")
        bell.notify()                          # wakes Minh, who has waited longest
        minh.cancel()                          # and in the same moment somebody calls Minh home
    await asyncio.wait({linh}, timeout=1)
    print(f"Python {platform.python_version()}: eaten by {', '.join(ate) or 'nobody'}, {len(eggs)} egg in the nest, "
          f"Linh {'has gone home' if linh.done() else 'is still asleep after 1 s'}")
    linh.cancel()

if sys.argv[1:] == ["all"]:                    # every Python that lies in the usual places on a Mac
    for python in ("/usr/bin/python3", "/opt/homebrew/bin/python3"):
        if os.path.exists(python):
            subprocess.run([python, __file__])
else:
    asyncio.run(afternoon())
