# step3.py: the holder asks again before the end, and some messages get lost.
from step2 import Clock, Holder
from step1 import Giver

LENGTH, EVERY, WAY = 10, 3, 0.0003


def run(lost, crash_at=None, log=print):
    """lost(t): is a question sent at time t lost? Returns (S1 stops, S2 gets it)."""
    giver, s1 = Giver(), Holder("S1", Clock(1 - 200e-6), 200e-6)
    giver_clock = Clock(1 + 200e-6)
    t = 0.0
    while t < s1.clock.real(s1.until) or t == 0.0:
        if crash_at is not None and t > crash_at:
            break
        if lost(t):
            log(f"{t:7.4f} s  S1 asks, no answer. It may go on until {s1.clock.real(s1.until):.4f}")
        else:
            answer = giver.ask("S1", LENGTH, giver_clock.read(t + WAY))
            s1.got(answer, s1.clock.read(t), s1.clock.read(t + 2 * WAY))
            log(f"{t:7.4f} s  S1 asks, yes. It may go on until {s1.clock.real(s1.until):.4f}")
        t += EVERY / s1.clock.rate                # 3 s on its own clock
    stops = s1.clock.real(s1.until) if crash_at is None else crash_at
    log(f"{stops:7.4f} s  S1 " + ("stops by itself" if crash_at is None else "crashes"))
    free = giver_clock.real(giver.end)
    assert giver.ask("S2", LENGTH, giver_clock.read(free - 0.001)) is None
    assert giver.ask("S2", LENGTH, giver_clock.read(free + 1e-9)) == LENGTH
    log(f"{free:7.4f} s  the giver's clock says 10 s are over, S2 gets the lease")
    return stops, free


if __name__ == "__main__":
    print("two questions get lost, the third gets through, then the cable breaks:")
    stops, free = run(lambda t: 1 < t < 8 or t > 10)
    assert stops < free
    print("\nthe same lease, and S1 crashes after 4 s:")
    run(lambda t: False, crash_at=4)
