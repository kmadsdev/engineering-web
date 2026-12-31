# How far apart are two words? Two rows instead of the whole grid. python3 ex3.py
def distance(a, b):
    above = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (x != y)))
        above = row
    return above[-1]

if __name__ == "__main__":
    for a, b in (("perla", "pearl"), ("peach", "peaches"), ("", "coin"), ("same", "same")):
        print(f"{a!r} and {b!r}: {distance(a, b)}")
