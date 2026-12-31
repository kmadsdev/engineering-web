# How many animals live in the zoo? The smallest version. python3 step1.py
ZOO = {"birds": {"parrots": 12, "owls": 5}, "reptiles": {"tortoises": 4}, "goats": 9}

def count(place):
    if isinstance(place, int):          # a keeper: counts, and asks nobody
        return place
    total = 0                           # a head: asks one after the other
    for part in place.values():
        total += count(part)            # the same question, one level lower
    return total

if __name__ == "__main__":
    print(count(ZOO), "animals")
