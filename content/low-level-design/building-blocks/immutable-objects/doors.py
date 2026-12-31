# Who enforces "never changes"? Four answers, from a promise to the processor. Run: python3 doors.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from start import start
from step1 import Price

price = Price(1999, "EUR", "regular")
object.__setattr__(price, "cents", 1799)
print("Python, object.__setattr__ on a frozen dataclass: now", price.cents)
print()
for extra in ([], ["--illegal-final-field-mutation=deny"]):
    done = start("Doors.java", options=extra)
    print("java", *extra, "Doors.java")
    for line in (done.stderr + done.stdout).splitlines():
        if not line.startswith("\tat"): print("  " + line.split(" in unnamed module")[0][:110])
print()
print(start("literal.c").stdout.rstrip())
