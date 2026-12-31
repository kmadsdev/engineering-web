# Exercise 4: three tries to pay. A number beside the state, and a condition on the arrow.
from step2 import ARROWS

def run(events):
    state, tries = "placed", 0
    for event in events:
        after = ARROWS.get((state, event), state)
        if (state, event) == ("paying", "declined"):
            tries += 1
            if tries == 3: after = "canceled"             # the guard: [third try]
        state = after
    return state, tries

print("two declined, then paid:", run(["pay", "declined"] * 2 + ["pay", "confirmed"]))
print("three declined:         ", run(["pay", "declined"] * 3))
