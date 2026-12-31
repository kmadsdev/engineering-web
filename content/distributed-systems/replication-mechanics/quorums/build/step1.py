# Step 1: Ferran changes some of three boards, a parent looks at some. Who misses the new note?
from itertools import combinations

BOARDS = ["pool", "school", "bakery"]

def missed(boards, written, looked):
    """All pairs (boards with the new note, boards the parent looks at) without a common board."""
    return [(w, r) for w in combinations(boards, written) for r in combinations(boards, looked)
            if not set(w) & set(r)]

if __name__ == "__main__":
    print("written  looked at  they miss each other in")
    for w, r in [(2, 1), (2, 2), (1, 2), (1, 3), (3, 1)]:
        bad = missed(BOARDS, w, r)
        every = len(list(combinations(BOARDS, w))) * len(list(combinations(BOARDS, r)))
        example = f"   new: {' + '.join(bad[0][0])}, seen: {' + '.join(bad[0][1])}" if bad else ""
        print(f"{w:7} {r:10}  {len(bad)} of {every} cases{example}")
        assert bool(bad) == (w + r <= len(BOARDS))      # the rule: they always meet if w + r > n
