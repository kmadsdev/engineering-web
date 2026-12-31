# How often does one barred address hit people who did nothing? Run: python3 ban.py
import math
VANDALS = 1 / 100_000                               # set: one user in 100,000 does damage on a given day

def hit(users):                                     # chance that at least one of them does
    return 1 - (1 - VANDALS) ** users

if __name__ == "__main__":
    for users in (1, 100, 1_000, 10_000, 100_000, 1_000_000):
        print(f"{users:9,} users behind one address: barred on {hit(users) * 100:7.3f} % of days")
    half = math.log(0.5) / math.log(1 - VANDALS)
    print(f"every second day from {half:,.0f} users on")
    assert abs(hit(100_000) - (1 - math.exp(-1))) < 1e-5
