# Exercise 3: two more alarm clocks, each with a name of its own.
import step3
from step2 import load

rows = load()
more = rows + [("placed", "unpaid", "canceled"), ("shipped", "lost", "canceled")]
print("before:", len(rows), "arrows,", step3.check(rows) or "no findings", "|", "; ".join(step3.waits(rows)))
step3.OURS |= {"unpaid", "lost"}                 # the shop's own clocks send them
print("after: ", len(more), "arrows,", step3.check(more) or "no findings", "|", "; ".join(step3.waits(more)) or "nobody waits for others only")

def run(rows, events):
    table, state = {(a, e): b for a, e, b in rows}, "placed"
    for event in events.split(): state = table.get((state, event), state)
    return state

one_name = rows + [("placed", "timeout", "canceled"), ("shipped", "timeout", "canceled")]
late = "pay confirmed pack hand_over timeout"    # the bank's old alarm rings when the parcel is on the van
print("late alarm, one name for all clocks:", run(one_name, late), "| a name for each:", run(more, late))
assert (run(one_name, late), run(more, late)) == ("canceled", "shipped")
