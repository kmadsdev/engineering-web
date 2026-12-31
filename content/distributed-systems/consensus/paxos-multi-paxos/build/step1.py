# Step 1: five notebooks and two kinds of call. No network and no clock yet. Run: python3 step1.py
class Acceptor:
    """An aunt with her notebook. These three fields are all that she has to remember."""
    def __init__(self, name):
        self.name, self.promised, self.ballot, self.value = name, 0, 0, None

    def prepare(self, n):                    # first call: "Promise not to listen to anybody below n"
        if n <= self.promised:
            return ("no", self.promised)
        self.promised = n
        return ("promise", self.ballot, self.value)      # and what she has noted so far

    def accept(self, n, value):              # second call: "Then note this, under number n"
        if n < self.promised:
            return ("no", self.promised)
        self.promised = self.ballot = n
        self.value = value
        return ("accepted", n)


def pick(promises, wish):
    """The rule on which everything rests: the noted value with the highest number, or else my own wish."""
    ballot, value = max((p[1:] for p in promises), key=lambda p: p[0])
    return value if ballot else wish


def propose(n, wish, aunts):
    answers = [a.prepare(n) for a in aunts]
    promises = [r for r in answers if r[0] == "promise"]
    if len(promises) < 3:
        return print(f"  number {n}: only {len(promises)} promises, give up")
    value = pick(promises, wish)
    noted = [a.accept(n, value)[0] for a in aunts].count("accepted")
    print(f"  number {n}: wanted {wish}, told them {value}, noted by {noted} of 5" + (", decided" if noted >= 3 else ""))


def show(aunts):
    for a in aunts:
        print(f"    {a.name:8} promised {a.promised}, noted " + (f"{a.value} under {a.ballot}" if a.value else "nothing"))


if __name__ == "__main__":
    print("Whoever calls first wins. Dorothea is away:")
    book = {}
    calls = [("Hilde", "June 14"), ("Zelda", "June 21"), ("Bettina", "June 14"), ("Winnie", "June 21")]
    calls += [(name, date) for name in ("Hilde", "Bettina", "Winnie", "Zelda") for date in ("June 14", "June 21")]
    refused = [call for call in calls if book.setdefault(call[0], call[1]) != call[1]]
    dates = list(book.values())
    print(f"  June 14: {dates.count('June 14')} of 5, June 21: {dates.count('June 21')} of 5. {len(refused)} later calls changed nothing")
    assert max(dates.count(d) for d in dates) == 2

    print("Two calls and a number:")
    hilde, bettina, dorothea, winnie, zelda = aunts = [Acceptor(n) for n in ("Hilde", "Bettina", "Dorothea", "Winnie", "Zelda")]
    propose(1, "June 14", [hilde, bettina, dorothea])
    propose(2, "June 21", [dorothea, winnie, zelda])
    print("  Kaya's words on Winnie's answering machine:", winnie.accept(1, "June 14"))
    show(aunts)
    assert {a.value for a in aunts} == {"June 14"}
