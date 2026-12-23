"""Does `await` make a call asynchronous for the customer? Run: python3 awaits.py     The seven calls are sleeps of Mare's medians."""
import asyncio, time

async def call(ms): await asyncio.sleep(ms / 1000)
async def mail_with_pdf(): await call(150); await call(40)

async def one_by_one():
    for ms in (20, 20, 160, 150, 40, 60, 30, 20): await call(ms)
async def side_by_side():
    for ms in (20, 20, 160): await call(ms)
    await asyncio.gather(mail_with_pdf(), call(60), call(30), call(20))
async def handed_over():
    for ms in (20, 20, 160, 5): await call(ms)
async def blocking():
    for ms in (20, 20, 160): await call(ms)
    time.sleep(0.3)                                 # a library without await: everybody on this thread stands still

async def main():
    for work in one_by_one, side_by_side, handed_over, blocking:
        worst, running = 0, True
        async def neighbor():                       # another visitor of the same thread, wants a turn every 5 ms
            nonlocal worst
            while running:
                t = time.perf_counter(); await asyncio.sleep(0.005); worst = max(worst, time.perf_counter() - t - 0.005)
        other, t = asyncio.create_task(neighbor()), time.perf_counter()
        await work()
        took, running = time.perf_counter() - t, False
        await other
        print(f"{work.__name__:13} customer waits {took * 1000:4.0f} ms, another visitor at most {worst * 1000:4.0f} ms late")
asyncio.run(main())
