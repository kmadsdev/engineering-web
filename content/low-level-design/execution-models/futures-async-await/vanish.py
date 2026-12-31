# A task that nobody holds disappears in the middle of its work. Run: python3 vanish.py
import asyncio
import gc
import weakref


async def job(wait):
    await wait()
    return "finished"


async def try_it(name, wait, keep):
    messages = []
    asyncio.get_running_loop().set_exception_handler(lambda loop, info: messages.append(info["message"]))
    task = asyncio.create_task(job(wait))
    look, kept = weakref.ref(task), task if keep else None
    del task
    await asyncio.sleep(0)                           # the job has begun and waits
    gc.collect()                                     # Python tidies up, as it does by itself now and then
    state = "still there" if look() else "gone"
    print(f"{name:42} {state:12} {messages[0] if messages else ''}")
    if look():
        look().cancel()
    return state


async def main():
    alone = lambda: asyncio.get_running_loop().create_future()      # only the job itself knows what it waits for
    clock = lambda: asyncio.sleep(0.05)                             # the loop's list of alarms knows it
    assert await try_it("nobody holds it, waits for a private future", alone, False) == "gone"
    assert await try_it("the same, but the result is kept", alone, True) == "still there"
    assert await try_it("nobody holds it, waits for the clock", clock, False) == "still there"

asyncio.run(main())
