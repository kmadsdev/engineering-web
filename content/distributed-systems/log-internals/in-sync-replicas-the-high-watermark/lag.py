# Lag counted in records against lag counted in time. A healthy follower and a producer that sends big batches.
# Run: python3 lag.py
CALM, BATCH, COPIES = 1, 6000, 40              # records per ms, records in a big batch, records a follower copies per ms

def second_by_ms(length=10_000, batches=(2000, 5000, 8000)):
    leader = follower = level = 0
    rows = []                                  # (ms, records behind, ms since the follower was level)
    for t in range(length):
        leader += CALM + (BATCH if t in batches else 0)
        follower = min(leader, follower + COPIES)
        if follower == leader:
            level = t
        rows.append((t, leader - follower, t - level))
    return rows

if __name__ == "__main__":
    rows = second_by_ms()
    over = [t for t, behind, _ in rows if behind > 4000]
    thrown = sum(1 for a, b in zip([-9] + over, over) if b - a > 1)
    longest = max(ms for _, _, ms in rows)
    assert abs(longest - BATCH / (COPIES - CALM)) < 2     # by hand: 6,000 / 39 = 154 ms
    print(f"healthy follower, 3 big batches in 10 s: up to {max(b for _, b, _ in rows):,} records behind, "
          f"over 4,000 {thrown} times")
    print(f"the same follower was never more than {longest} ms from level")
    print(f"dead follower, 1 record a minute: 4,000 records behind after {4000 / 60:.1f} hours, 30 s behind after 30 s")
