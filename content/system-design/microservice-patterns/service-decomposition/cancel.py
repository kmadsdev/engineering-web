# Ana cancels while the parcel is on its way: every order of the events, each note once or twice.  Run: python3 cancel.py
from collections import Counter
from functools import lru_cache

RULES = {"as on this page": set(), "canceled at the click": {"click"}, "delivery forgets the question": {"forget"},
         "shop believes each yes": {"twice"}}

def step(event, order, kettles, parcel, notes, wrong):
    """One event. Returns the new state of the shop, the parcel, and the notes on their way (each may come twice)."""
    notes = dict(notes)
    if event == "buy":                       # one transaction: the kettle, the order, the note
        order, kettles, notes["order"] = "placed", kettles - 1, 2
    elif event == "click" and order == "placed":     # before "buy" there is nothing to cancel
        order, notes["question"] = "cancel asked", 2
        if "click" in wrong:
            order, kettles = "canceled", kettles + 1
    elif event == "van":
        parcel = "shipped"
    elif event == "order" and parcel is None:
        parcel = "packed"
    elif event == "question":
        answer = "too late" if parcel == "shipped" else "yes"
        if answer == "yes" and not (parcel is None and "forget" in wrong):
            parcel = "stopped"               # also if the order's note isn't here yet
        notes[answer] = 2
    elif event == "yes" and (order == "cancel asked" or "twice" in wrong):
        order, kettles = "canceled", kettles + 1
    elif event == "too late" and order == "cancel asked":
        order = "placed"
    return order, kettles, parcel, tuple(sorted(notes.items()))

def play(wrong):
    @lru_cache(None)
    def ends_of(todo, order, kettles, parcel, notes):
        """All ways to go on from here, counted by how they end."""
        moves = [(e, todo - {e}, notes) for e in sorted(todo)]
        moves += [("van", todo, notes)] if parcel == "packed" else []
        for name, left in notes:             # a note comes for the first time, or once more
            if left:
                moves.append((name, todo, tuple((n, k - (n == name)) for n, k in notes)))
        ends = Counter() if moves else Counter({(order, kettles, parcel): 1})
        for event, rest, on_the_way in moves:
            ends += ends_of(rest, *step(event, order, kettles, parcel, on_the_way, wrong))
        return ends
    return ends_of(frozenset({"buy", "click"}), None, 7, None, ())

if __name__ == "__main__":
    print("rule                           canceled, but shipped  wrong number of kettles")
    for name, wrong in RULES.items():
        ends = play(frozenset(wrong))
        shipped = any(o == "canceled" and p == "shipped" for o, _, p in ends)
        count = any(k != (7 if o == "canceled" else 6) for o, k, _ in ends)
        print(f"{name:30} {'happens' if shipped else 'never':>21}  {'happens' if count else 'never':>23}")
        if not wrong:
            assert set(ends) == {("canceled", 7, "stopped"), ("placed", 6, "shipped")}
            print(f"  ({sum(ends.values()):,} orders of the events, and only two endings)")
