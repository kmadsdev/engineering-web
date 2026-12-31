# step5.py: the holder falls asleep between its look at the clock and its answer.
from step2 import Clock, Holder

real = 0.0                                        # the world's time, we push it ourselves
s1 = Holder("S1", Clock(), 200e-6)
s1.got(10, sent=0.0, received=0.0006)


def answer(sleep=0.0, look_again=False):
    global real
    if s1.clock.read(real) >= s1.until:
        return "refuses, the lease is over"
    real += sleep                                 # garbage collector, or the host pauses us
    if look_again and s1.clock.read(real) >= s1.until:
        return "looks again and refuses"
    late = real - s1.clock.real(s1.until)
    return "answers from memory" + (f", {late:.1f} s AFTER the end" if late > 0 else "")


for start, sleep, again in [(5.0, 0.0, False), (9.0, 15.0, False), (9.0, 15.0, True), (24.0, 0.0, False)]:
    real = start
    print(f"{start:4.1f} s  sleeps {sleep:4.1f} s, second look: {'yes' if again else 'no ':3}  S1 {answer(sleep, again)}")
