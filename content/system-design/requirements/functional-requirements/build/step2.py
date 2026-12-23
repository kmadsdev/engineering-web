# Step 2: ten numbered sentences. Which cells do they decide, and which does nobody decide?
from step1 import STATES, EVENTS

SAME = "same"                                     # the order stays in its state
SENTENCES = {                                     # number: (states, event, new state, what the shop does)
    "R1": (["placed"], "bank says yes", "paid", "thank the customer"),
    "R2": (["paid"], "picker starts", "picking", "show the shelf"),
    "R3": (["picking"], "label printed", "packed", "print the label"),
    "R4": (["packed"], "van leaves", "in the van", "mail the parcel number"),
    "R5": (["in the van"], "parcel at the door", "delivered", "note the date"),
    "R6": (["placed", "paid", "picking"], "customer cancels", "canceled", "give back what was paid"),
    "R7": (["packed", "in the van"], "customer cancels", SAME, "refuse, show the way back"),
    "R8": (["placed"], "bank says no", "canceled", "tell the customer"),
    "R9": (["paid", "picking"], "shelf is empty", "canceled", "give back what was paid"),
    "R10": (["in the van", "delivered"], "parcel comes back", "returned", "give back what was paid"),
}

def table(sentences):
    cells = {}
    for number, (states, event, new, action) in sentences.items():
        for state in states:
            if (state, event) in cells:           # two sentences for one cell: a person has to decide
                raise ValueError(f"{number} and {cells[state, event][0]} both decide {state} / {event}")
            cells[state, event] = (number, state if new == SAME else new, action)
    return cells

def show(cells):
    print(f"{'':19}" + "".join(f"{s:>11}" for s in STATES))
    for event in EVENTS:
        print(f"{event:19}" + "".join(f"{cells.get((s, event), ['.'])[0]:>11}" for s in STATES))
    print("decided:", len(cells), "of", len(STATES) * len(EVENTS))

if __name__ == "__main__":
    show(table(SENTENCES))
