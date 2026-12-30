"""The clock of the slow motion, computed from set values. Run: python3 timeline.py"""
WAY, COMMIT, LIMIT, PAUSE, LOOK = 40, 3, 10_000, 5_000, 20   # milliseconds: one way, one write, limit, first pause, until a worker looks
def rows():
    t = 0; out = [(t, "the dispatcher has committed event and slip", "waiting, attempts 0")]
    t += LOOK + COMMIT; begin = t
    out.append((t, "a worker takes the slip", "sending, attempts 1, lease 20 s"))
    t += 2 * 2 * WAY; out.append((t, "connection and encryption stand, POST goes out", "the same"))
    t += WAY; out.append((t, "Bo's server has the event", "the same"))
    t += COMMIT; out.append((t, "it's in the notebook, 200 goes back", "the same"))
    out.append((t + 20, "the answer gets lost", "the same"))
    t = begin + LIMIT; out.append((t, "10 s are over, the worker hangs up", "the same"))
    t += COMMIT; noted = t; out.append((t, "it writes: no answer", "waiting, attempts 1, next in 5 s"))
    t = noted + PAUSE + LOOK + COMMIT; out.append((t, "a worker takes the slip again", "sending, attempts 2, lease 20 s"))
    t += 5 * WAY; out.append((t, "Bo's server has the event again", "the same"))
    t += COMMIT; out.append((t, "the number is in the notebook, 200 goes back", "the same"))
    t += WAY; out.append((t, "the worker hears 200", "the same"))
    t += COMMIT; out.append((t, "it writes: delivered", "delivered, attempts 2"))
    return out
if __name__ == "__main__":
    print(f"{'time':>9}  {'what happens':48}the slip says")
    for t, what, slip in rows(): print(f"{t / 1000:7.3f} s  {what:48}{slip}")
    assert rows()[3][0] == 20 + 3 + 160 + 40 == 223 and rows()[-1][0] == 15_295
