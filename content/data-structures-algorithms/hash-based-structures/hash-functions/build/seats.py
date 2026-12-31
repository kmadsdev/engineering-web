# Step 1: two simple rules. Run: python3 seats.py
from guests import GUESTS

TABLES = 30

def numbers(name):                      # A = 1, B = 2 ... Z = 26
    return [ord(letter) - 64 for letter in name.upper()]

def first_letter(name):                 # A is table 0, B is table 1
    return numbers(name)[0] - 1

def add_up(name):                       # after table 29 comes table 0 again
    return sum(numbers(name)) % TABLES

def fill(rule, names=GUESTS):           # how many people sit at each table
    seats = [0] * TABLES
    for name in names:
        seats[rule(name)] += 1
    return seats

def report(title, rule, names=GUESTS):
    seats = fill(rule, names)
    print(f"{title:13} fullest {max(seats):3}   emptiest {min(seats)}   nobody at {seats.count(0)} tables")

if __name__ == "__main__":
    report("first letter", first_letter)
    report("add up", add_up)
    for name in ("Nora", "Arno", "Roan"):
        print(name, numbers(name), "sum", sum(numbers(name)), "-> table", add_up(name))
