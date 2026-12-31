# The event loop of Python itself: 20,000 waits with a time limit of an hour. Run: python3 asyncio_timers.py
import asyncio, sys, tracemalloc
from asyncio import base_events

async def waits(count):
    loop = asyncio.get_running_loop()
    alive = loop.call_later(1800, print)                   # one live timer that lies before all canceled ones
    before, most = tracemalloc.get_traced_memory()[0], 0
    for _ in range(count):
        await asyncio.wait_for(asyncio.sleep(0), 3600)     # done at once, so the limit is canceled
        most = max(most, len(loop._scheduled))
    grown = tracemalloc.get_traced_memory()[0] - before
    alive.cancel()
    return most, grown

if __name__ == "__main__":
    tracemalloc.start()
    print("Python", sys.version.split()[0])
    rule = base_events._MIN_SCHEDULED_TIMER_HANDLES
    for name, least in (("with the clean-up of 2014", rule), ("clean-up switched off", 10**9)):
        base_events._MIN_SCHEDULED_TIMER_HANDLES = least
        most, grown = asyncio.run(waits(20_000))
        print(f"{name:26} at most {most:6,} entries, {grown / 1e6:4.1f} MB more at the end")
