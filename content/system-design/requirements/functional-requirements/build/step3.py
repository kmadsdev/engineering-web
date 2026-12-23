# Step 3: ask about the open cells, and write down the answers. Run: python3 step3.py   or   step3.py growth
import sys
from step1 import STATES, EVENTS
from step2 import SENTENCES, SAME, table, show

ALL = dict(SENTENCES)
ALL["R11"] = (["placed", "paid", "picking"], "address changes", SAME, "store the new address")
ALL["R12"] = (["packed", "in the van", "delivered", "canceled", "returned"], "address changes", SAME, "refuse, say why")
ALL["R14"] = (["canceled"], "bank says yes", SAME, "give back what was paid")
ALL["R15"] = (["delivered", "returned"], "customer cancels", SAME, "refuse, show the return page")
CAME_BY = [("paid", "bank says yes"), ("picking", "picker starts"), ("packed", "label printed"), ("in the van", "van leaves"),
           ("delivered", "parcel at the door"), ("returned", "parcel comes back"),
           ("canceled", "customer cancels"), ("canceled", "bank says no"), ("canceled", "shelf is empty")]

def full(without=None):                           # without="R14" leaves this sentence out
    cells = table({number: rule for number, rule in ALL.items() if number != without})
    for state, event in CAME_BY if without != "R13" else []:    # R13: old news changes nothing
        for old in (event, "bank says yes"):
            cells.setdefault((state, old), ("R13", state, "nothing, it's old news"))
    for event in EVENTS if without != "R16" else []:                    # R16: whatever is left goes to a person
        for state in STATES:
            cells.setdefault((state, event), ("R16", state, "put it on the list of the operations team"))
    return cells

def growth():                                     # cells decided after the first n sentences
    owner = [number for number, _, _ in full().values()]
    rows, total = [], 0
    for n in range(1, 17):
        total += owner.count(f"R{n}")
        rows.append((f"R{n}", owner.count(f"R{n}"), total))
    return rows

if __name__ == "__main__":
    if sys.argv[1:] == ["growth"]:
        for number, own, total in growth():
            print(f"{number:4} decides {own:2}   together {total:2} of 80 = {total / 80:4.0%}")
    else:
        show(full())
