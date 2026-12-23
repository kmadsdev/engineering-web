"""Where should the line between copied and pulled accounts lie? Run: python3 line.py
5 million people post on a day, two posts each. The account of rank k has 20 M / k^a followers."""
N, TOP, MEAN, SERVERS, SPEED = 5_000_000, 20_000_000, 200, 54, 100_000

def total(a, n=N):                              # sum of k^-a for k = 1..n: 10,000 terms, then Euler and Maclaurin
    m = min(n, 10_000); s = sum(k ** -a for k in range(1, m + 1))
    return s if n == m else s + (n ** (1 - a) - m ** (1 - a)) / (1 - a) + (n ** -a - m ** -a) / 2

lo, hi = 0.5, 0.99                              # find the a that gives 200 followers on average
for _ in range(60):
    a = (lo + hi) / 2
    lo, hi = (a, hi) if TOP * total(a) / N > MEAN else (lo, a)
copies = 10e6 * MEAN / 86_400
assert round(copies) == 23_148 and abs(TOP * total(a) / N - MEAN) < 0.01

def row(line):                                  # accounts, share of all copies, and what a reader meets
    n = int((TOP / line) ** (1 / a)) if line <= TOP else 0
    share = total(a, n) / total(a) if n else 0
    return n, share, copies * (1 - share), share * 20, n * 800 * 16, min(line, TOP) / (SPEED - 2.94 * copies * (1 - share)), n * 2 * SERVERS / 86_400

if __name__ == "__main__":
    print(f"exponent {a:.3f}, the middle account has {TOP / (N / 2) ** a:.0f} followers, number 10 has {TOP / 10 ** a:,.0f}")
    print("      line  accounts  of all copies  copies/s  lists per open  memory  last copy at the peak  copies/s to servers")
    for line in (TOP + 1, 1_000_000, 100_000, 10_000, 1_000):
        n, share, c, lists, mem, t, own = row(line)
        name = "none" if line > TOP else f"{line:,}"
        print(f"{name:>10}{n:10,}{share:14.1%}{c:11,.0f}{lists:15.1f}{mem / 1e6:8,.1f} MB{t:21,.2f} s{own:21,.2f}")
    # by hand: the pairs of an average open. 20 of 300 followed accounts post on a day, two posts each
    assert 50e6 * 20 * 2 == 10e6 * MEAN == 2e9
    assert round(copies * 300 / 200) == 34_722 and 34_722 * 2.94 > SPEED        # with 100 sleeping followers per post the peak doesn't fit
