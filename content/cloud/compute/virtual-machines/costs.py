"""Prices, CPU credits and exits of the page. Run: python3 costs.py"""
HOURS, LIST, COMMIT, SPOT = 730, 0.192, 0.192 * 0.72, 0.192 * 0.41

def month(hours):
    return hours * LIST, HOURS * COMMIT

def credits(balance, day=lambda h: 0.60 if 8 <= h < 20 else 0.05, days=2):
    """t3.medium: 2 vCPUs, earns 24 credits an hour, one credit = one vCPU for a minute."""
    out = [(0, balance)]
    for minute in range(days * 1440):
        use = 2 * day(minute // 60 % 24)
        balance = min(576, max(0, balance + 24 / 60 - use))
        out.append(((minute + 1) / 60, balance))
    return out

def empty(curve):
    return [round(h, 1) for (_, a), (h, b) in zip(curve, curve[1:]) if a > 1e-6 >= b]

def main():
    print(f"a month without a break: list {month(HOURS)[0]:.2f}, commitment {month(HOURS)[1]:.2f}, "
          f"spot {HOURS * SPOT:.2f}")
    even = HOURS * COMMIT / LIST
    print(f"commitment pays from {even:.1f} hours a month = {even / HOURS:.0%}")
    curve = credits(192)
    print("credits at 8:00, at midnight, at 8:00:", *(round(curve[m * 60][1]) for m in (8, 24, 32)))
    print("empty at hour", *empty(curve))
    used, earned = 2 * 60 * (12 * 0.60 + 12 * 0.05), 24 * 24
    print(f"a day uses {used:.0f} credits and earns {earned}: {used - earned:.0f} too many = "
          f"{(used - earned) / 60:.0f} vCPU hours x 0.05 = ${(used - earned) / 60 * 0.05:.2f}")
    print(f"a month of t3.medium {HOURS * 0.0416:.2f} + {(used - earned) / 60 * 0.05 * HOURS / 24:.2f}, "
          f"of m6i.large {HOURS * 0.096:.2f}")
    for exits in (1_000, 10_000, 100_000):
        print(f"{exits:>7} exits/s x 1.5 us = {exits * 1.5e-6:.2%} of one vCPU")
    bucket = (10 - 1) * 600
    print(f"bucket {bucket} Gbit, refilled at 1 Gbit/s in {bucket / 60:.0f} minutes")
    assert abs(used - earned - 360) < 1e-9
    assert abs(even / HOURS - 0.72) < 1e-9 and empty(curve) == [15.0, 36.5]

if __name__ == "__main__":
    main()
