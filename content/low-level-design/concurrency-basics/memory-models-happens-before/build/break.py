# Break it: somebody adds the label, and puts the line below the flag. Run: python3 break.py
from step2 import one_memory, possible
from step3 import any_order

READER = " | r1 = flag acquire; r2 = jars; r3 = label"
for name, writer in (("label above the flag", "jars = 42; label = 7; flag = 1 release"),
                     ("label below the flag", "jars = 42; flag = 1 release; label = 7")):
    print(name)
    for what, wanted in (("jars", {"r1": 1, "r2": 0}), ("label", {"r1": 1, "r3": 0})):
        for model in (one_memory, any_order):
            print(f"  flag up, no {what:6}{model.__name__:11}{'possible' if possible(writer + READER, wanted, model) else '-'}")
