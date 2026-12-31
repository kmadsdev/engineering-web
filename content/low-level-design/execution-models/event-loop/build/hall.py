# Break it: the evening of Level 1 on the loop of step 2, with a clock that we turn by hand (seconds of the scene).
# Run: python3 hall.py calm ulises        (calm, ulises, pieces, paek, masters, basti, rounds, or nothing for all)
import random
import sys
from step2 import TimerLoop

STOP, LONG, BREAK, EVENING = 8, 240, 3600, 7200      # one stop, Ulises, when he begins, two hours
NEVER = float("inf")


class Hall(TimerLoop):
    def __init__(self, boards, seed, plan):
        super().__init__()
        self.clock, self.dice, self.plan = 0, random.Random(seed), plan
        self.special = 9 if plan in ("basti", "rounds") else 17
        self.due, self.waits, self.began, self.own, self.hands = {}, [], None, 0, 0
        for board in boards:
            self.think(board)

    def now(self):
        return self.clock

    def sleep(self, pause):
        self.clock += pause or 0

    def think(self, board):                          # 3 to 11 minutes, 7 on average, then a hand goes up
        pause = self.dice.uniform(180, 660)
        self.due[board] = self.clock + pause
        self.later(pause, self.visit, board)

    def visit(self, board):
        if self.began is None and board == self.special and self.clock >= BREAK and self.plan != "calm":
            self.began, self.due[board] = self.clock, NEVER
            getattr(self, self.plan)(board)
        else:
            self.waits.append(self.clock - self.due[board])
            self.clock += STOP
            self.think(board)

    def finish(self, board):
        self.own = self.clock - self.began
        self.hands = sum(due <= self.clock for due in self.due.values())
        self.think(board)

    def ulises(self, board):                         # four minutes at one board
        self.clock += LONG
        self.finish(board)

    masters = ulises                                 # the same, but only 20 boards belong to this loop

    def pieces(self, board, left=24):                # ten seconds, then "I'll come back"
        self.clock += 10
        if left > 1:
            self.soon(self.pieces, board, left - 1)
        else:
            self.finish(board)

    def paek(self, board):                           # a photo goes to Paek, and his answer comes back like a hand
        self.clock += STOP
        self.later(LONG, self.answer, board)

    def answer(self, board):
        self.clock += STOP
        self.finish(board)

    def basti(self, board):                          # "one more!", thirty moves, and she stays
        for _ in range(30):
            self.clock += STOP
        self.finish(board)

    def rounds(self, board, left=30):                # the same thirty moves, one per round
        self.clock += STOP
        if left > 1:
            self.soon(self.rounds, board, left - 1)
        else:
            self.finish(board)

    def play(self):
        while self.clock < EVENING:
            self.collect()
            self.run_round()
        return self


def many(plan, evenings=100):
    rows = []
    for seed in range(evenings):
        tables = [range(1, 21), range(21, 41)] if plan == "masters" else [range(1, 41)]
        halls = [Hall(boards, 2 * seed + half, plan).play() for half, boards in enumerate(tables)]
        waits = [wait for hall in halls for wait in hall.waits]
        rows.append((len(waits), max(waits), sum(wait > 120 for wait in waits), halls[0].hands, halls[0].own))
    return [sum(column) / evenings for column in zip(*rows)] + [max(row[1] for row in rows)]


PLANS = {"calm": "nothing special", "ulises": "Ulises: 4 minutes in one stop", "pieces": "Ulises: 24 stops of 10 s",
         "paek": "Ulises: Paek thinks next door", "masters": "Ulises: two masters, 20 boards each",
         "basti": "Basti: 30 moves in one stop", "rounds": "Basti: one move per round"}

if __name__ == "__main__":
    wanted = sys.argv[1:] or list(PLANS)
    if any(name not in PLANS for name in wanted):
        sys.exit("Which evening? One or more of: " + ", ".join(PLANS))
    print("mean of 100 evenings, in seconds      stops  longest wait  waits over 120  hands up then  he is done after  longest of all")
    for name in wanted:
        stops, longest, over, hands, own, worst = many(name)
        tail = f"{hands:15.0f}{own:18.0f}" if own else f"{'-':>15}{'-':>18}"
        print(f"{PLANS[name]:36}{stops:7.0f}{longest:14.0f}{over:16.0f}{tail}{worst:16.0f}")
