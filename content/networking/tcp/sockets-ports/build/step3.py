# Step 3: the other side. Miriam has the numbers 1 to 30, and each one rests for 60 s after its game.
# Run: python3 step3.py, or python3 step3.py half, or python3 step3.py second
import sys

class Numbers:
    def __init__(self, low=1, high=30, rest=60):
        self.low, self.high, self.rest = low, high, rest
        self.busy = {}                                     # (number, place, desk) -> free again at
        self.start = 0

    def connect(self, now, place, desk):
        size = self.high - self.low + 1
        for tries in range(1, size + 1):                   # first every second number, then the others
            i = tries - 1
            half = (size + 1) // 2
            step = 2 * ((self.start + i) % half) if i < half else 2 * (i - half) + 1
            number = self.low + step
            if self.busy.get((number, place, desk), 0) <= now:
                self.busy[number, place, desk] = float("inf")
                self.start = step // 2 + 1
                return number, tries
        raise OSError("EADDRNOTAVAIL")

    def close(self, now, number, place, desk):             # who ends the game lets its number rest
        self.busy[number, place, desk] = now + self.rest

def play(every, places, seconds=120):
    miriam, opened, refused, shown = Numbers(), 0, 0, None
    for now in range(0, seconds, every):
        place = places[(now // every) % len(places)]
        try:
            number, tries = miriam.connect(now, *place)
            miriam.close(now, number, *place)
            opened += 1; state = "a number at every try"
        except OSError as e:
            refused += 1; state = str(e)
        if now in (0, 14, 15, 29) and state != "EADDRNOTAVAIL" and every == 1 and len(places) == 1:
            print(f"t = {now:>2} s  number {number:>2} after {tries:>2} tries")
        elif state != shown: print(f"t = {now:>2} s  {state}")
        shown = state
    return opened, refused

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    desks = [("Ansgar", 443), ("Ansgar", 444)] if mode == "second" else [("Ansgar", 443)]
    opened, refused = play(2 if mode == "half" else 1, desks)
    print(f"in 120 s: {opened} games, {refused} refused")
    assert opened == {"": 60, "half": 60, "second": 120}[mode]
