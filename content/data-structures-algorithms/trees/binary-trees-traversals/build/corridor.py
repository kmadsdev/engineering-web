# Break it: a corridor of a million chambers, with calls, with our own rope, with threads. python3 corridor.py
import step1, step2, step4

CHAMBERS, count, ignore = 1_000_000, [], lambda key: None
try:
    step1.walk(step2.corridor(CHAMBERS), count.append, ignore, ignore)
except RecursionError:
    print(f"calls:    RecursionError, only {len(count)} chambers reached")
print(f"own rope: {step2.walk(step2.corridor(CHAMBERS), ignore, ignore, ignore):,} knots, finished")
print(f"threads:  {step4.west_to_east(step2.corridor(CHAMBERS), ignore):,} laid, no rope, finished")
