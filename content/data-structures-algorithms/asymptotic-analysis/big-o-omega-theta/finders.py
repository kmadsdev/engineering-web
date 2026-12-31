"""Three ways to find a doubled guest among eight names, step by step. Run: python3 finders.py [short]"""
import sys
GUESTS = ["Mei", "Karim", "Zelda", "Jonas", "Priya", "Karim", "Oskar", "Lena"]


def every_pair(names):
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            yield f"{names[i]} = {names[j]}?", names[i] == names[j]


def sort_first(names):
    names = list(names)
    for i in range(1, len(names)):
        j = i
        while j > 0:
            yield f"{names[j]} before {names[j - 1]}?", False
            if names[j - 1] <= names[j]:
                break
            names[j - 1], names[j] = names[j], names[j - 1]
            j -= 1
    for i in range(1, len(names)):
        yield f"{names[i - 1]} = {names[i]}?", names[i - 1] == names[i]


def with_a_set(names):
    seen = set()
    for name in names:
        yield f"{name} in the set?", name in seen
        seen.add(name)


def run(way, names):
    steps = []
    for text, found in way(names):
        steps.append(text)
        if found:
            break
    return steps


if __name__ == "__main__":
    ways = [run(way, GUESTS) for way in (every_pair, sort_first, with_a_set)]
    assert [w[-1] for w in ways] == ["Karim = Karim?"] * 2 + ["Karim in the set?"]
    if sys.argv[1:] != ["short"]:
        print(f"{'step':>4}  {'every pair':<17} {'sort, then neighbors':<23} set")
        for k in range(max(map(len, ways))):
            row = [w[k] if k < len(w) else "" for w in ways]
            print(f"{k + 1:>4}  {row[0]:<17} {row[1]:<23} {row[2]}".rstrip())
    unique = GUESTS[:5] + ["Ruben"] + GUESTS[6:]
    for title, way, steps in zip(("every pair", "sort first", "set"), (every_pair, sort_first, with_a_set), ways):
        print(f"{title:<11} found after {len(steps):>2} steps, without a double {len(run(way, unique)):>2}")
