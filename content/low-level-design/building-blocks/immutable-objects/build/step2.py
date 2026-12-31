# Step 2: one thread reads a price in two steps, another one changes it in between.
import sys, threading
from step1 import PencilPrice, Price

OLD, NEW = (1999, "regular"), (1799, "birthday week")

class Shop:
    pan = None                          # the green arrow: leads to the newest price

def one_round(way):
    shop, seen = Shop(), []
    shop.pan = (PencilPrice if way == "pencil" else Price)(1999, "EUR", "regular")
    half_read, written = threading.Barrier(2, timeout=10), threading.Barrier(2, timeout=10)

    def gideon():
        pan = shop.pan                  # look at the arrow once
        cents = pan.cents
        half_read.wait(); written.wait()
        if way == "twice":
            pan = shop.pan              # a mistake: look at the arrow again
        seen.append((cents, pan.label))

    def freya():
        half_read.wait()
        if way == "pencil":
            shop.pan.cents = 1799       # rub out and write, field by field
            shop.pan.label = "birthday week"
        else:
            shop.pan = shop.pan.reduced(10, "birthday week")    # a new price, then the arrow
        written.wait()

    threads = [threading.Thread(target=gideon), threading.Thread(target=freya)]
    for t in threads: t.start()
    for t in threads: t.join()
    return seen[0]

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "pencil"
    if way not in ("pencil", "ink", "twice"):
        sys.exit("say pencil, ink or twice")
    results = [one_round(way) for _ in range(1000)]
    torn = [r for r in results if r not in (OLD, NEW)]
    print(f"{way}: {len(torn)} of {len(results)} rounds read a price that never existed")
    print("one of them:" if torn else "every round read:", (torn or results)[0])
