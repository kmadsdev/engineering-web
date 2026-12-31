# The whole machine as 63 bytes: 7 rows of 9, one byte per pair of state and event.
# Run: python3 bytes.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import EVENTS, STATES, load

table = bytearray(len(STATES) * len(EVENTS))             # 63 zeros: nothing is allowed
for state, event, after in load():
    table[STATES.index(state) * 9 + EVENTS.index(event)] = STATES.index(after) + 1

print("events:", ", ".join(f"{i} {e}" for i, e in enumerate(EVENTS)))
print(" " * 14 + "  ".join(str(i) for i in range(9)))
for i, state in enumerate(STATES):
    print(f"{i + 1} {state:11} {table[i * 9:i * 9 + 9].hex(' ')}")
print(len(table), "bytes,", table.count(0), "of them zero")

def step(state, event): return table[(state - 1) * 9 + event] or state

place = (4 - 1) * 9 + EVENTS.index("cancel")
print(f"packed (4) and cancel ({EVENTS.index('cancel')}): byte {place} holds {table[place]}, {STATES[table[place] - 1]}")
assert step(5, EVENTS.index("cancel")) == 5              # shipped and cancel: a zero, the state stays
