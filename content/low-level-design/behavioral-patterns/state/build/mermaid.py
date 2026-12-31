# mermaid.py: answer to exercise 2. The table draws its own diagram.
from step2 import TABLE

arrows = {}
for (state, event), (new, _) in TABLE.items():
    if new != state:
        arrows.setdefault((state, new), []).append(event)
print("stateDiagram-v2")
print("    [*] --> OFF")
for (state, new), events in arrows.items():
    print(f"    {state} --> {new}: {', '.join(events)}")
