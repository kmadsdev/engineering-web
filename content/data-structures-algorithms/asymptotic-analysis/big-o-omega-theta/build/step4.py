"""Step 4: repair the slow finder, measure the repair, and compare the two at the size that's coming."""
from step3 import every_pair, meter

def with_a_set(names):
    seen = set()
    for name in names:
        if name in seen:
            return True
        seen.add(name)
    return False

# the repair has to give the right answer first
assert with_a_set(["Mei", "Karim", "Zelda", "Karim"]) and not with_a_set(["Mei", "Karim"]) and not with_a_set([])

if __name__ == "__main__":
    slow = meter(every_pair)
    fast = meter(with_a_set)
    n, spent = slow[-1]
    print(f"every_pair at 1,000,000, calculated: {spent * (1e6 / n) ** 2 / 3600:.1f} hours")
    n, spent = fast[-1]
    print(f"with_a_set at 1,000,000, calculated: {spent * 1e6 / n:.2f} s")

