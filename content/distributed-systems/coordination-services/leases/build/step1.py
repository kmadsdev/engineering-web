# step1.py: a right that ends by itself. Times are in seconds.
LONGEST = 60                                      # no lease is ever longer than this


class Giver:
    def __init__(self):
        self.holder, self.end = None, 0.0

    def ask(self, who, length, now):
        if not 0 < length <= LONGEST:
            raise ValueError("no such length")
        if self.holder not in (None, who) and now < self.end:
            return None                           # somebody else still has it
        self.holder, self.end = who, now + length
        return length                             # a length, never an end


if __name__ == "__main__":
    giver = Giver()
    for now, who in [(0, "S1"), (4, "S2"), (9.9, "S2"), (10, "S2")]:
        answer = giver.ask(who, 10, now)
        print(f"{now:5.1f} s  {who} asks: " + ("no" if answer is None else f"yes, {answer} s from now"))
