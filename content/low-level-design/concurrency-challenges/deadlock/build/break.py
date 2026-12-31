# Ways to break the rule "smaller number first". Run: python3 break.py
from step2 import as_written, by_number, explore

def rings(first, second):                    # waits for a bell in the middle: gives the first lock back, and takes it again
    return [("takes", first), ("takes", second), ("gives back", first), ("takes", first), ("gives back", first), ("gives back", second)]

cases = {"two transfers by number": [by_number(17, 42), by_number(42, 17)],
         "a report takes 42 before 17": [by_number(17, 42), as_written(42, 17)],
         "a transfer from 17 to 17": [by_number(17, 17)],
         "gives 17 back and takes it again, with 42 in hand": [by_number(17, 42), rings(17, 42)]}
for name, plans in cases.items():
    way, _ = explore(plans)
    print(f"{name}: {'never stuck' if way is None else ', '.join(way)}")
