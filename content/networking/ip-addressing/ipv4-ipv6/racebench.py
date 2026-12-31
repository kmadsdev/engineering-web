# Measures step 4: how exactly does the race keep its times? Ten runs per kind of IPv6.
# Run: python3 racebench.py
import asyncio, os, platform, statistics, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step4 import race, WAYS

async def once(mode):
    async def greet(reader, writer):
        writer.close()
    v4 = await asyncio.start_server(greet, "127.0.0.1", 0)
    v6 = await asyncio.start_server(greet, "::1", 0)
    a, b = [("IPv6", "::1", v6.sockets[0].getsockname()[1], WAYS[mode][0]),
            ("IPv4", "127.0.0.1", v4.sockets[0].getsockname()[1], WAYS[mode][1])]
    start = time.perf_counter()
    winner = await race([a, b], lambda text: None)
    spent = (time.perf_counter() - start) * 1000
    v4.close(); v6.close()
    return winner, spent

print("Python %s, %s %s, 10 runs each" % (platform.python_version(), platform.system(), platform.machine()))
print("IPv6 is   won by  expected   median    fastest to slowest")
for mode, expected in (("healthy", 200), ("slow", 300), ("slower", 450), ("broken", 450)):
    runs = [asyncio.run(once(mode)) for _ in range(10)]
    times = sorted(t for _, t in runs)
    assert len({w for w, _ in runs}) == 1
    print("%-9s %-6s  %5d ms   %5.1f ms  %5.1f to %5.1f ms" % (mode, runs[0][0], expected, statistics.median(times), times[0], times[-1]))
