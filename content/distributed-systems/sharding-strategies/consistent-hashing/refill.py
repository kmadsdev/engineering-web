# How many reads does the database see after a fifth cache server is switched on? python3 refill.py
# Set: 1,000,000 cards, 20,000 reads/s spread evenly over them, 1 % misses on a normal day, database 6,000 loads/s.
CARDS, READS, NORMAL, LIMIT = 1_000_000, 20_000, 0.01, 6_000


def run(cold, step=0.01):
    rows, t, refused = [], 0.0, 0.0
    while t <= 300:
        asked = READS * (cold + (1 - cold) * NORMAL)
        rows.append((t, asked, cold))
        served = min(asked, LIMIT)
        refused += (asked - served) * step
        cold -= READS * cold * (served / asked) / CARDS * step       # each served first read brings one card back
        t += step
    return rows, refused


if __name__ == "__main__":
    print("seconds   old rule: asked/s  cold     ring: asked/s  cold")
    (old, lost_old), (ring, lost_ring) = run(0.80), run(0.20)
    for s in (0, 10, 30, 60, 90, 120, 180, 240, 300):
        a, b = old[s * 100], ring[s * 100]
        print(f"{s:7} {a[1]:18,.0f} {a[2]:6.1%} {b[1]:18,.0f} {b[2]:6.1%}")
    over = next(t for t, asked, _ in old if asked <= LIMIT)
    print(f"old rule: above the limit for {over:.0f} s, {lost_old:,.0f} reads refused. ring: {lost_ring:,.0f} refused")
