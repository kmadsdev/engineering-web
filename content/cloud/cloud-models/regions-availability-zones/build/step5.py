"""Step 5, break it: three copies called A, B and C, and B was built in the wrong building."""
from step2 import Copy
from step3 import run, show
def zones_that_stop_us(copies):
    """Every zone whose loss leaves no majority. Has to be empty."""
    majority = len(copies) // 2 + 1
    return [z for z in sorted({c.zone for c in copies}) if sum(c.zone != z for c in copies) < majority]

if __name__ == "__main__":
    wrong = lambda: [Copy("A", "A"), Copy("B", "A"), Copy("C", "C")]
    show("before anything fails", run(wrong(), 2, lambda c: False))
    show("zone C gone", run(wrong(), 2, lambda c: c.zone == "C"))
    show("zone A gone", run(wrong(), 2, lambda c: c.zone == "A"))
    print("zones that stop us:", zones_that_stop_us(wrong()))
