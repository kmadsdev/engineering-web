"""Step 4: merge while you read, in the order that Python has used since version 3.11."""
import step1
import step3

def level(start, left, right, total):
    """How deep the seam between two neighbors lies in an ideal tree. The root is level 1."""
    a = 2 * start + left                    # twice the middle of the left piece
    b = a + left + right                    # twice the middle of the right piece
    depth = 1
    while (a << depth) // (2 * total) == (b << depth) // (2 * total):
        depth += 1
    return depth

def join(k, piles, seams, tell):
    """Merges piles[k] with its right neighbor."""
    piles[k:k + 2] = [step1.merge(piles[k], piles[k + 1])]
    seams.pop(k)
    tell("joined", len(piles[k]), [len(p) for p in piles], seams)

def sort(photos, tell=lambda *words: None):
    piles, seams, start, last = [], [], 0, 0        # seams[k] lies between piles[k] and piles[k + 1]
    while start < len(photos):
        run, end = step3.next_run(photos, start)
        if piles:
            new = level(start - last, last, len(run), len(photos))
            while seams and seams[-1] > new:        # deeper seams are closed first
                join(len(piles) - 2, piles, seams, tell)
            seams.append(new)
        piles.append(run)
        tell("found", len(run), [len(p) for p in piles], seams)
        start, last = end, len(run)
    while len(piles) > 1:                           # nothing left to find
        k = len(piles) - 2
        if k > 0 and len(piles[k - 1]) < len(piles[k + 1]):
            k -= 1                                  # the shorter neighbor of the middle one goes first
        join(k, piles, seams, tell)
    return piles[0] if piles else []

if __name__ == "__main__":
    lengths = [5, 3, 3, 14, 2, 2]                   # six pieces, each one begins with an older photo
    photos = [(100 - 10 * k + p, "") for k, n in enumerate(lengths) for p in range(n)]
    sort(photos, lambda what, n, piles, seams: print(f"{what:6} {n:2}   piles {piles}   seams {seams}"))
