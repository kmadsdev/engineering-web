# Two judges: one checks the rule, the other compares with a sorted list. Run: python3 step2.py
import bisect, random
from step1 import push, pop

def broken_at(heap):
    """The first place whose item is earlier than the one above it, or None."""
    return next((i for i in range(1, len(heap)) if heap[i] < heap[(i - 1) // 2]), None)

def compare(rounds, steps, seed):
    """Random pushes and pops on a heap and on a sorted list. Both must give the same answers."""
    rng, longest = random.Random(seed), 0
    for _ in range(rounds):
        heap, line = [], []
        few = rng.choice([3, 50, 10**9])                   # with 3 different values, nearly all are equal
        for _ in range(steps):
            if line and rng.random() < 0.45:
                assert pop(heap) == line.pop(0)
            else:
                x = rng.randrange(-few, few)
                push(heap, x)
                bisect.insort(line, x)
            assert broken_at(heap) is None and len(heap) == len(line)
            longest = max(longest, len(heap))
        assert [pop(heap) for _ in line] == line           # and empty both at the end
    return longest

if __name__ == "__main__":
    print("300 rounds of 400 steps: the same answers. Longest heap:", compare(300, 400, seed=22))
    print("the rule in [20, 50, 35, 245, 75, 160, 45] breaks at:", broken_at([20, 50, 35, 245, 75, 160, 45]))
    print("the rule in [20, 50, 35, 40, 75, 160, 45] breaks at:", broken_at([20, 50, 35, 40, 75, 160, 45]))
