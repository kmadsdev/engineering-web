# How many connections are still open t seconds after a proxy stopped taking new ones? Run: python3 drain.py
# Model: connections end by chance at a constant rate, so exp(-t / mean) of them are left. Real ones have longer tails.
from math import exp
KINDS = (("web pages, mean 100 s", 100), ("large downloads, mean 10 min", 600), ("chat, mean 4 h", 14_400))
if __name__ == "__main__":
    print(f"{'still open after':<31}{'30 s':>8}{'5 min':>8}{'1 h':>8}{'8 h':>8}")
    for name, mean in KINDS:
        print(f"{name:<31}" + "".join(f"{exp(-t / mean):>8.1%}" for t in (30, 300, 3600, 28_800)))
    per_proxy = 1_000_000 // 12
    print(f"one of 12 proxies holds {per_proxy:,} connections")
    print(f"all closed in one second: {per_proxy:,} handshakes/s for the other 11, the normal rate is 10,000/s")
    print(f"closed evenly over 300 s: {per_proxy / 300:,.0f}/s")
    assert abs(exp(-3) - 0.0498) < 1e-4
