# Exercise 2: from a measured speedup to the share that can't be divided. Run: python3 answer2.py
def share(speedup, n):                          # Amdahl's formula, solved for s
    return (1 / speedup - 1 / n) / (1 - 1 / n)

for n, speedup in ((2, 1.9), (4, 3.4), (8, 5.6)):
    print(f"{n} servers, {speedup} times as fast: {share(speedup, n):.1%} can't be divided")
s = share(5.6, 8)
print(f"at most {1 / s:.0f} times, and 16 servers give {1 / (s + (1 - s) / 16):.1f}")
