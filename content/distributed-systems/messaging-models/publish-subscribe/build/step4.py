# Step 4: a box has room for three, and there are three answers to a full one. Time counts in weeks.
import sys
from step2 import show
from step3 import PatternShop

MAIL = [(1, "crime.night-train", 17), (2, "sea.captain-moss", 40), (3, "crime.inspector-fig", 6),
        (5, "crime.night-train", 18), (6, "sea.captain-moss", 41), (7, "crime.inspector-fig", 7)]

class SmallBoxShop(PatternShop):
    def __init__(self, answer, room=3):
        if answer not in ("oldest", "newest", "wait") or room < 1:
            raise ValueError("answer is oldest, newest or wait, and a box has room for at least 1")
        super().__init__()
        self.answer, self.room, self.lost = answer, room, []

    def publish(self, subject, issue):
        names = self.who(subject)
        full = [name for name in names if len(self.boxes[name]) >= self.room]
        if full and self.answer == "wait":
            return False                                 # nobody gets it before there's room for all
        for name in names:
            if name in full and self.answer == "newest":
                self.lost.append((subject, issue))
                continue
            if name in full:
                self.lost.append(self.boxes[name].popleft())
            self.boxes[name].append((subject, issue))
        return True

    def week_ends(self):
        pass

def play(answer, back=9, end=12, shop=None):
    shop = shop or SmallBoxShop(answer)
    for name, pattern in (("Kwame", "crime.night-train"), ("Kwame", "sea.captain-moss"),
                          ("June", "crime.night-train"), ("Halloran", "crime.*")):
        shop.subscribe(name, pattern)
    shop.publish("crime.inspector-fig", 5)               # in his box when he leaves
    parcels, got, sent = list(MAIL), {name: [] for name in ("Kwame", "June", "Tove", "Halloran")}, {}
    for week in range(1, end + 1):
        if week == 4:
            shop.subscribe("Tove", "crime.night-train")
        for turn in ("before the mail", "after the mail"):
            while turn == "after the mail" and parcels and parcels[0][0] <= week and shop.publish(*parcels[0][1:]):
                sent[parcels.pop(0)] = week
            for name in got:
                if name in shop.boxes and (name != "Halloran" or week >= back):
                    got[name] += [(issue, week) for issue in shop.collect(name)]
        shop.week_ends()
    return shop, got, sent, parcels

def report(answer, **options):
    shop, got, sent, parcels = play(answer, **options)
    late = [f"{show([p[1:]])} by {week - p[0]}" for p, week in sent.items() if week > p[0]]
    print(f"full box: {answer}")
    print("  Halloran finds  ", show(issue for issue, week in got["Halloran"]))
    print("  thrown away     ", show(shop.lost))
    print("  weeks too late  ", ", ".join(late) or "nothing")
    return shop, got, sent, parcels

if __name__ == "__main__":
    for answer in sys.argv[1:] or ("oldest", "newest", "wait"):
        report(answer)
    lost = lambda answer: [issue for subject, issue in play(answer)[0].lost]
    assert (lost("oldest"), lost("newest"), lost("wait")) == ([5, 17], [18, 7], [])
