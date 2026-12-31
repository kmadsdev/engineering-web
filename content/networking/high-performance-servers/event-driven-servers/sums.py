# The sums of this page, each with its check. Run: python3 sums.py
import math
MS = 1e-3; US = 1e-6
say = lambda what, value: print(f"{what:66} {value}")
conns, rate, work, slow = 10_000, 4_000, 50 * US, 100 * MS
walk = conns * 15 / 3600; assert 41.6 < walk < 41.7
say("the walk past 10,000 doors at 15 s each", f"{walk:.1f} hours")
busy = rate * work; assert round(busy, 3) == 0.2
say("the reference server without slow requests", f"{busy * 100:.0f} % of its core")
threads, loop, stack = 16_667, 258, 8 * 2 ** 20
say("10,000 connections, as measured here: threads against loop", f"{conns * threads / 1e6:.0f} MB, {conns * loop / 1e6:.1f} MB")
say("address space for 10,000 stacks of 8 MiB", f"{conns * stack / 2 ** 30:.0f} GiB")
scan = conns * 0.3 * US; turn = scan / (1 - busy); assert abs(turn - (scan + rate * turn * work)) < 1e-12
say("poll over 10,000, at 0.3 us each", f"{scan / MS:.1f} ms")
say("one whole turn with poll, and requests per turn", f"{turn / MS:.2f} ms, {rate * turn:.0f}")
queue = rate * slow; drain = queue / (1 / work - rate); hit = rate * (slow + drain)
assert abs(drain - 25 * MS) < 1e-9 and round(hit) == 500
say("waiting at the end of a 100 ms job, and time until they're gone", f"{queue:.0f}, {drain / MS:.0f} ms")
say("requests delayed by one job, and their mean wait", f"{hit:.0f}, {slow / 2 / MS:.0f} ms")
share = hit / rate; p99 = slow * (1 - 0.01 / share)
say("one such job a second: delayed requests, p99 wait, core", f"{share * 100:.1f} %, {p99 / MS:.0f} ms, {(busy + slow) * 100:.0f} %")
lamps = 30 / 3; dark = lamps / (1 - 1 / 3); assert round(dark, 6) == 15
say("the ward after half an hour in room 12: lamps, minutes until dark", f"{lamps:.0f}, {dark:.0f}")
say("one full core of 8 on the machine's graph", f"{100 / 8:.1f} %")
lines = 4096 // 6; assert lines == 682
say("lines of 'water' in one read of 4,096 bytes, and their time", f"{lines}, {lines * work / MS:.0f} ms")
say("steps in a heap of 10,000 timers, and per second at 4,000 moves", f"{math.ceil(math.log2(conns))}, {math.ceil(math.log2(conns)) * rate:,}")
each = 64e9 / 10e6; kernel = 4_224; thread = kernel + 16_384 + 4_096; assert kernel + loop < each < thread
say("10 million in 64 GB: bytes for each, left for a note", f"{each:,.0f}, {each - kernel:,.0f}")
say("the same with a thread each on Linux, at least", f"{thread:,} bytes, {thread * 10e6 / 1e9:.0f} GB")
say("10 million packets a second on 8 cores", f"{8 / 10e6 * 1e9:.0f} ns for each")
