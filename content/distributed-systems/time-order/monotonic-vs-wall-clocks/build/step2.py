# Step 2: the hourglass. The same counter, read without the base that the keeper can change.
from step1 import Machine as Tower, wait

class Machine(Tower):
    def mono(self): return self.count

if __name__ == "__main__":
    for turn in (0, -1300, +1300):
        for name in ("wall", "mono"):
            m = Machine()
            true, _ = wait(m, getattr(m, name), 4500, {3000: lambda: m.step(turn)})
            print(f"hand turned by {turn:+6,} ms   waiting on {name}   in truth {true:6,.0f} ms")
    m = Machine()                         # a payment that takes 200 ms, and the step falls into it
    w, g = m.wall(), m.mono()
    m.run(120); m.step(-1300); m.run(80)
    print(f"\npayment of 200 ms   wall says {m.wall() - w:,.0f} ms   mono says {m.mono() - g:,.0f} ms")
    assert m.mono() - g == 200
