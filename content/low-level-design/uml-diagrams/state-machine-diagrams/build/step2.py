# Step 2: the order. Its arrows come from a file, and a refused event gets an answer.
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATES = ["placed", "paying", "paid", "packed", "shipped", "delivered", "canceled"]
EVENTS = ["pay", "confirmed", "declined", "timeout", "cancel", "pack", "hand_over", "deliver", "returned"]
WISHES = {"pay", "cancel", "pack", "hand_over"}  # somebody asks. The others report what has happened

def load(path=os.path.join(HERE, "order.txt")):
    with open(path) as f:
        return [tuple(line.split()) for line in f if line.strip() and not line.startswith("#")]

ARROWS = {(state, event): after for state, event, after in load()}

def answer(state, event):
    """What the shop does with this event: (new state, answer)."""
    if state not in STATES or event not in EVENTS:
        return state, "unknown name, refused"
    if (state, event) in ARROWS:
        return ARROWS[state, event], "done"
    if any(e == event and after == state for (_, e), after in ARROWS.items()):
        return state, "perhaps a repeat"         # this event leads to where we already are
    if event in WISHES:
        return state, "refused"                  # a wish can be turned down
    if event == "timeout":
        return state, "ignored"                  # the alarm clock rang for a wait that is over
    return state, "kept, a person looks"         # it has happened in the world, "no" doesn't undo it

if __name__ == "__main__":
    state = "placed"
    for event in sys.argv[1:]:
        after, words = answer(state, event)
        print(f"{state:10}{event:11}->  {after:10}{words}")
        state = after
