# The strip with a second row, "which coin was the last", and the way back. python3 step4.py
def fill(amount, coins):
    if amount < 0 or any(c < 1 for c in coins):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    best, last = [0] + [None] * amount, [None] * (amount + 1)
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] is not None:
                if best[a] is None or best[a - coin] + 1 < best[a]:
                    best[a], last[a] = best[a - coin] + 1, coin
    return best, last

def pay(amount, coins):                 # a list of coins, or None if it can't be paid
    best, last = fill(amount, coins)
    if best[amount] is None:
        return None
    given = []
    while amount > 0:
        given.append(last[amount])
        amount -= last[amount]
    return given

if __name__ == "__main__":
    best, last = fill(12, (1, 4, 6))
    print("amount   ", *(f"{a:2}" for a in range(13)))
    print("coins    ", *(f"{b:2}" for b in best))
    print("last coin", *(f"{x or '-':>2}" for x in last))
    for amount, coins in ((8, (1, 4, 6)), (27, (1, 4, 6)), (8, (4, 6)), (7, (4, 6))):
        print(f"{amount} with coins {coins}: {pay(amount, coins)}")
