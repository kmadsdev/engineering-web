# Step 2: a rule in which the order counts. Run: python3 times.py
from seats import TABLES, numbers, report

def number(name, times=623, start=0):
    h = start
    for n in numbers(name):
        h = (h + n) * times % 1000      # add, multiply, keep the last three digits
    return h

def table(name, times=623, start=0):
    return number(name, times, start) * TABLES // 1000   # 0 to 999 becomes 0 to 29

if __name__ == "__main__":
    report("times 623", table)
    for name in ("Nora", "Arno", "Roan", "Anna", "Anne"):
        print(f"{name}  {number(name):03}  -> table {table(name)}")
