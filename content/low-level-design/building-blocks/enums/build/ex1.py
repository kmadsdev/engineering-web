# Exercise 1: a comparison of two lists that refuses a new meaning for an old number.
from step5 import OLD, PAINTED, APPENDED

def check(old, new, retired=()):                # retired: every number that was ever taken off the list
    problems = [f"{n} was {name}, now {new.get(n, 'gone')}" for n, name in old.items() if new.get(n, name) != name]
    problems += [f"{n} was used before, now {new[n]}" for n in new if n in retired]
    problems += [f"{n} {name} is gone, but not retired" for n, name in old.items() if n not in new and n not in retired]
    return problems or ["ok, new: " + ", ".join(f"{n} {new[n]}" for n in new if n not in old)]

SHORT = {1: "green", 3: "red"}                  # yellow is given up
REUSED = {1: "green", 2: "purple", 3: "red"}    # and a year later somebody finds the 2 free
for name, result in {"painted": check(OLD, PAINTED), "appended": check(OLD, APPENDED), "shorter": check(OLD, SHORT),
                     "reused": check(SHORT, REUSED), "reused, retired {2}": check(SHORT, REUSED, {2})}.items():
    print(f"{name:20}", result)
assert check(OLD, PAINTED) == ["3 was red, now purple"]
assert check(OLD, SHORT, {2}) == ["ok, new: "]
