# Step 1: Goran's desk. Six arrows, and everything else does nothing.
import sys

ARROWS = {
    ("boarding",     "lock"):  "bars locked",
    ("bars locked",  "open"):  "boarding",
    ("bars locked",  "start"): "on the track",
    ("on the track", "brake"): "back",
    ("back",         "open"):  "leaving",
    ("leaving",      "next"):  "boarding",
}

if __name__ == "__main__":
    state = "boarding"
    for button in sys.argv[1:]:
        if button not in {b for _, b in ARROWS}: sys.exit(f"the desk has no button '{button}'")
        after = ARROWS.get((state, button))      # None: no arrow starts here with this button
        print(f"{state:13}{button:7}->  {after or 'nothing happens'}")
        state = after or state
    print("the lamp is at:", state)
