# How many clicks a second does the small broker of build/ take? One connection, loopback, no copies, clicks of 1 KB.
# "sealed": the inside of a batch stays closed. "opened": the broker unpacks every click and packs it again. Fifteen rounds, each way in turn. The fastest one counts, because the others were disturbed by the rest of the computer.
import os, sys, tempfile, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import birds, sheet
from step3 import Line, Station


class Opens(Station):
    def put(self, n, wait, raw):
        return super().put(n, wait, sheet([click for _, click in birds(raw)]))


def rate(kind, size, calls):
    with tempfile.TemporaryDirectory() as home:
        broker = kind(home)
        line, raw = Line(broker.port), sheet(["x" * 998] * size)
        start = time.perf_counter()
        for _ in range(calls):
            line.ask(b"P", 17, raw=raw)
        spent = time.perf_counter() - start
        assert broker.folders[17].next == size * calls
        broker.server.shutdown()
        broker.server.server_close()
        return size * calls / spent


print("clicks in a batch   sealed, clicks/s (slowest round)   calls/s   opened, clicks/s (slowest round)")
best = {}
for size, calls in ((1, 4000), (10, 3000), (100, 1000), (1000, 80)):
    got = {Station: [], Opens: []}
    for _ in range(15):
        for kind in got:
            got[kind].append(rate(kind, size, calls))
    a, b = (sorted(got[k], reverse=True) for k in (Station, Opens))
    print(f"{size:17}   {a[0]:12,.0f} ({a[-1]:,.0f}) {a[0] / size:12,.0f}   {b[0]:12,.0f} ({b[-1]:,.0f})")
    best[size] = 1e6 * size / a[0]                                 # microseconds for one call
each = (best[1000] - best[1]) / 999
print(f"by hand: a call costs {best[1] - each:.0f} us, and each click in it {each:.2f} us more")
for size in (10, 100):
    print(f"  so {size} clicks should take {best[1] + each * (size - 1):.0f} us, and took {best[size]:.0f}")
    assert best[size] < 1.6 * (best[1] + each * (size - 1)), "disturbed: measure again"
print(f"a batch of 1,000 brings {best[1] * 1000 / best[1000]:.0f} times as many clicks as single ones")
