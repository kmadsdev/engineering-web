# Exercise 1: from n to n - 1 servers, which share of the connections changes its server?
def moved(n):
    plates = range(n * (n - 1) * 100)
    return sum(p % n != p % (n - 1) for p in plates) / len(plates)
for n in (4, 12, 40):
    print(f"{n} to {n - 1}: {moved(n):.1%} move, {1 / n:.1%} have to, {moved(n) - 1 / n:.1%} for nothing")
