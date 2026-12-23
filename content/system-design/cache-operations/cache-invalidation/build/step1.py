"""One price change and one reader: every order in which their steps can fall."""
from itertools import combinations

READER = ["look", "read", "store"]

def orders(a, b):
    for places in combinations(range(len(a) + len(b)), len(a)):
        left, right = iter(a), iter(b)
        yield [next(left) if i in places else next(right) for i in range(len(a) + len(b))]

def play(order, copy):
    price, busy, seen = 59, False, None
    for step in order:
        if step == "commit": price = 49
        if step == "delete": copy = None
        if step == "look": busy = copy is None      # a copy is there: the reader is done
        if step == "read" and busy: seen = price
        if step == "store" and busy: copy = seen
    return copy in (None, price)                    # nothing there, or the right price

if __name__ == "__main__":
    for writer in (["commit", "delete"], ["delete", "commit"]):
        for copy in (59, None):
            wrong = [o for o in orders(writer, READER) if not play(o, copy)]
            print(f"{', then '.join(writer):20} {'old copy there' if copy else 'no copy yet':15} {len(wrong)} of 10 orders end wrong")
            for o in wrong: print("    " + " ".join(o))
