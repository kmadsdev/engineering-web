# Break it: "only one of us brings the dessert". Each looks into her own book, sees no name, and writes hers.
from step1 import NAMES
from step2 import all_orders
from step3 import meet

def write_first():
    books, baked = {n: {} for n in NAMES}, []
    for day, name in enumerate(["Berit", "Dagny"], 1):
        if "dessert" not in books[name]:                           # her own book is all that she asks
            books[name]["dessert"] = (f"2026-07-0{day}", name, "brings the dessert")
            baked.append(name)
    for a, b in next(all_orders()):
        meet(books[a], books[b])
    return baked, {books[n]["dessert"][1] for n in NAMES}

def call_first(reachable):
    books, baked = {n: {} for n in NAMES}, []
    for day, name in enumerate(["Berit", "Dagny"], 1):
        if any(other not in reachable for other in NAMES):
            continue                                               # somebody didn't answer: she doesn't know, so no
        if all("dessert" not in books[other] for other in NAMES):
            for other in NAMES:
                books[other]["dessert"] = (f"2026-07-0{day}", name, "brings the dessert")
            baked.append(name)
    return baked

if __name__ == "__main__":
    baked, books_say = write_first()
    print("write first:              baked by", *baked, "| all four books say", *books_say)
    print("call first:               baked by", *call_first(NAMES))
    print("call first, Alma is away: baked by", *(call_first(NAMES[1:]) or ["nobody"]))
