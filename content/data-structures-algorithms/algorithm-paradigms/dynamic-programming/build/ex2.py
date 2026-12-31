# The till has a number of each coin. State: how many kinds are allowed, and the amount. python3 ex2.py
CANNOT = float("inf")

def pay(amount, till):                  # till: {coin: how many are there}
    if amount < 0 or any(coin < 1 or many < 0 for coin, many in till.items()):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    table = [[0] + [CANNOT] * amount]
    kinds = sorted(till)
    for coin in kinds:
        above, row = table[-1], []
        for a in range(amount + 1):
            most = min(till[coin], a // coin)
            row.append(min(above[a - n * coin] + n for n in range(most + 1)))
        table.append(row)
    if table[-1][amount] == CANNOT:
        return None
    given = []
    for i in range(len(kinds), 0, -1):  # the way back: how many of this kind?
        n = next(n for n in range(till[kinds[i - 1]] + 1)
                 if n * kinds[i - 1] <= amount and table[i - 1][amount - n * kinds[i - 1]] + n == table[i][amount])
        given += [kinds[i - 1]] * n
        amount -= n * kinds[i - 1]
    return given

if __name__ == "__main__":
    print("many fours:   ", pay(8, {1: 10, 4: 10, 6: 10}))
    print("one four:     ", pay(8, {1: 10, 4: 1, 6: 10}))
    print("and one 1:    ", pay(8, {1: 1, 4: 1, 6: 10}))
