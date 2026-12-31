"""How many looks a long stretch costs. Run: python3 gallop.py"""
def gallop(older, length):
    """older(k): is photo k of this pile older than the other pile's top? Returns how many are, and the looks."""
    looks, low, step = 0, -1, 1             # photos up to low are older for sure
    while step - 1 < length:
        looks += 1
        if not older(step - 1):
            break
        low, step = step - 1, step * 2
    high = min(step - 1, length)            # this one is younger, or the pile ends here
    while high - low > 1:
        middle = (low + high) // 2
        looks += 1
        if older(middle):
            low = middle
        else:
            high = middle
    return low + 1, looks

print("photos in a row   one by one   doubling only   7 single looks, then doubling")
for stretch in (0, 1, 2, 3, 4, 5, 6, 7, 10, 20, 42, 100, 1000):
    found, looks = gallop(lambda k: k < stretch, 100_000)
    assert found == stretch
    mixed = stretch + 1 if stretch < 7 else 7 + gallop(lambda k: k < stretch - 7, 100_000)[1]
    print(f"{stretch:15,} {stretch + 1:12,} {looks:15} {mixed:20}")

share = {k: 0.5 ** k for k in range(1, 40)}             # random data: half of the stretches have length 1, a quarter 2, ...
cost = {k: gallop(lambda p: p < k, 100_000)[1] for k in share}
print("\nrandom data, looks per stretch: one by one", f"{sum(share[k] * (k + 1) for k in share):.2f}, doubling only {sum(share[k] * cost[k] for k in share):.2f}")
print(f"doubling is worse for {100 * sum(share[k] for k in share if cost[k] > k + 1):.0f} % of the stretches",
      f"and better for {100 * sum(share[k] for k in share if cost[k] < k + 1):.0f} %")
