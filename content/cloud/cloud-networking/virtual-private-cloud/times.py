"""The first packet of a connection and the ones after it, in microseconds. Run: python3 times.py"""
ASK, BUILD, WIRE, FAST = 100, 50, 10 + 60 * 4.9, 1       # mapping question, slow path, zone A to zone B, fast path
def trip(first, a="H1", b="H2"):                                         # one way: (what, time when it's done)
    t, out = 0, []
    for what, cost in ((f"{a} asks the mapping service", ASK), (f"{a} decides, stores the action and wraps", BUILD)) if first else ((f"{a} finds the action and wraps", FAST),):
        t += cost; out.append((what, t))
    t += WIRE; out.append((f"the packet reaches {b}", t))
    for what, cost in ((f"{b} asks where the sender lives", ASK), (f"{b} checks the rules, unwraps, delivers", BUILD)) if first else ((f"{b} finds the action, unwraps, delivers", FAST),):
        t += cost; out.append((what, t))
    return out
clock = 0
for name, first, *hosts in (("SYN", True), ("SYN-ACK", False, "H2", "H1"), ("ACK", False)):
    print(name)
    for what, t in trip(first, *hosts): print(f"  {clock + t:7,.0f} µs  {what}")
    clock += trip(first)[-1][1]
one, later = trip(True)[-1][1], trip(False)[-1][1]
assert (one, later) == (100 + 50 + 304 + 100 + 50, 1 + 304 + 1)
print(f"first packet {one:.0f} µs, every later one {later:.0f} µs, difference {one - later:.0f} µs")
print("packets  average cost in one host, µs")
for n in (1, 10, 100, 10_000):
    print(f"{n:7,}  {(BUILD + (n - 1) * FAST) / n:8.3f}")
assert (BUILD + 9 * FAST) / 10 == 5.9
