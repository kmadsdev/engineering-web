# Step 5: two lines, two adders, a chip in the line, and a crash at 10:00:17.
import heapq, itertools, random, sys
from step1 import coins, money

LINES = {"A": coins, "B": random.Random(5).choices([10, 20, 50, 100], [25, 20, 25, 30], k=10_000)}
WAY = {"A": 0.2, "B": 1.5}                       # seconds from the reader to the adders. B's way is longer
FROM = {"A": 4290, "B": 3890}                    # here the film begins
TO = {"A": 4330, "B": 3930}                      # and here the lines end
CARD = ("A", 4303)                               # Minna's coin: somebody wants to thank her
STORE = 0.1                                      # seconds until a slip is safe

def adder_of(cents):
    return "Ivy" if cents == 100 else "Ruben"

def right_sum(adder, places):
    return sum(c for line, end in places.items() for c in LINES[line][:end] if adder_of(c) == adder)

START = {a: right_sum(a, FROM) for a in ("Ruben", "Ivy")}
RIGHT = sum(right_sum(a, TO) for a in START)

def play(wait=True, tray=True, crash=17.0, tell=None):
    events, order, life = [], itertools.count(), 0
    def at(t, what, *args):
        heapq.heappush(events, (round(t, 2), next(order), life, what, args))
    def say(t, text):
        if tell is not None:
            tell.append((t, text))
    def due(line):                               # one coin every 0.7 s, the first after the bell at 10.35
        return 10.35 + 0.7 * (place[line] - FROM[line] - 10)
    def start(t, note):
        """Everything that is in memory comes from the last complete envelope."""
        nonlocal place, total, chips, held, cards
        place, total = dict(note["place"]), dict(note["total"])
        chips, held, cards = {"Ruben": set(), "Ivy": set()}, {"Ruben": [], "Ivy": []}, []
        for line in LINES:
            at(max(t, due(line)), "read", line)
    def add(t, adder, line, n):
        cents = LINES[line][n]
        total[adder] += cents
        if (line, n) == CARD:
            say(t, f"Ivy adds Minna's coin, {line} {n:,}")
            (cards if tray else mailed).append((t, "Minna"))

    place = total = chips = held = cards = None
    mailed, slips, full = [], {}, {"place": FROM, "total": START, "cards": []}
    start(0, full)
    for t in (10.0, 20.0, 30.0):
        at(t, "bell", round(t / 10) + 1)
    if crash:
        at(crash, "crash")
    while events:
        t, _, born, what, args = heapq.heappop(events)
        if born != life and what not in ("bell", "back"):
            continue                             # it was on its way when the crash came
        if what == "read":
            line, = args
            if place[line] < TO[line]:
                at(t + WAY[line], "coin", line, place[line])
                place[line] += 1
                at(max(t + 0.1, due(line)), "read", line)
        elif what == "coin":
            line, n = args
            adder = adder_of(LINES[line][n])
            if wait and line in chips[adder]:    # its chip has come, the other one hasn't
                held[adder].append((line, n))
                say(t, f"{adder} lets {line} {n:,} ({money(LINES[line][n])}) wait")
            else:
                add(t, adder, line, n)
        elif what == "bell" and place:
            slips = {"place": dict(place), "total": {}, "cards": []}
            say(t, f"bell {args[0]}: places A {place['A']:,} and B {place['B']:,} are noted, a chip goes into each line")
            for line in LINES:
                at(t + WAY[line], "chip", line)
        elif what == "chip":
            line, = args
            for adder in ("Ruben", "Ivy"):
                chips[adder].add(line)
                if len(chips[adder]) == 2:       # both chips are here: write the slip, then go on
                    slips["total"][adder] = total[adder]
                    say(t, f"both chips are here. {adder}'s slip: {money(total[adder])}")
                    waiting, held[adder], chips[adder] = held[adder], [], set()
                    for coin in waiting:
                        add(t, adder, *coin)
            if len(slips["total"]) == 2:
                slips["cards"], cards = cards, []
                at(t + STORE, "full", slips)
            else:
                say(t, f"the chip of line {line} is here")
        elif what == "full":
            full, = args                         # from now on this is the envelope to go back to
            mailed += full["cards"]
            say(t, f"the envelope is complete. Cards mailed: {len(full['cards'])}")
        elif what == "crash":
            say(t, f"crash. Ruben had {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, places A {place['A']:,} and B {place['B']:,}")
            life, place = life + 1, None         # a new life: whatever was on its way is lost
            at(t + 2, "back")
        elif what == "back":
            start(t, full)
            say(t, f"back to the envelope: Ruben {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, places A {place['A']:,} and B {place['B']:,}")
    off = sum(total.values()) - RIGHT
    return total, off, len(mailed)

if __name__ == "__main__":
    words = sys.argv[1:]
    if set(words) - {"nowait", "direct"}:
        sys.exit("usage: python3 step5.py [nowait] [direct]")
    film = []
    total, off, letters = play("nowait" not in words, "direct" not in words, tell=film)
    for t, text in film:
        print(f"10:00:{t:05.2f}  {text}")
    print(f"at the end: Ruben {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, off by {off / 100:+.2f}, Minna got {letters} card(s)")
