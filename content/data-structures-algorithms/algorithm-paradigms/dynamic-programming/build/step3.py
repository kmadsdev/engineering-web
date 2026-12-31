# Perla's strip: fill it from left to right, no function calls itself. python3 step3.py
from step1 import COINS, CANNOT

def strip(amount, coins=COINS):
    best = [0] + [CANNOT] * amount
    for a in range(1, amount + 1):
        for last in coins:
            if last <= a and best[a - last] + 1 < best[a]:
                best[a] = best[a - last] + 1
    return best

if __name__ == "__main__":
    print("amount", *(f"{a:2}" for a in range(13)))
    print("coins ", *(f"{b:2}" for b in strip(12)))
    print("5,000 needs", strip(5000)[5000], "coins")
