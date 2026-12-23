"""Break it: one delete in 1,000 gets lost, for 60 days. Who notices?"""
import random

KEYS, DELETES, LOST, DAYS, LOOKS = 100_000, 20_000, 1 / 1000, 60, 1_000

def run(expiry):
    """Time in days. expiry = life of a copy, or None. A copy that ends is made again at once."""
    rng = random.Random(81)
    made = [-rng.random() * (expiry or 1) for _ in range(KEYS)]
    wrong, seen, lost, found_after, found_random = {}, [], 0, 0, 0      # wrong: key -> when it ends
    for n in range(DELETES * DAYS):
        now, key = n / DELETES, rng.randrange(KEYS)
        if rng.random() < LOST:
            lost += 1
            wrong[key] = now + expiry - (now - made[key]) % expiry if expiry else float("inf")
        else:
            wrong.pop(key, None)
            made[key] = now
        if n % (DELETES // LOOKS) == 0:                                 # 1,000 looks a day, two ways
            found_after += wrong.get(key, 0) > now                      # at a key that was just deleted
            found_random += wrong.get(rng.randrange(KEYS), 0) > now     # at any key
        if n % DELETES == DELETES - 1:
            seen.append(sum(end > now for end in wrong.values()))
    return lost, seen, found_after, found_random

if __name__ == "__main__":
    for expiry in (None, 1):
        lost, seen, after, anywhere = run(expiry)
        print(f"expiry {'1 day' if expiry else 'none'}: {lost:,} deletes lost, mean of the last 30 days {sum(seen[30:]) / 30:.1f} wrong copies")
        print(f"    1,000 looks a day find {after} at keys just deleted, {anywhere} at random keys")
    print(f"by hand with 1 day: {DELETES:,} x {LOST} x 1 / 2 = {DELETES * LOST / 2:.0f}")
