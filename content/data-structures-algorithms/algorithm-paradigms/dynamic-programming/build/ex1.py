# In how many ways can 8 be paid? The order of the two loops decides what is counted. python3 ex1.py
def check(amount, coins):
    if amount < 0 or any(c < 1 for c in coins) or len(set(coins)) < len(coins):
        raise ValueError("an amount from 0 on, and coins from 1 on, each named once")

def heaps(amount, coins):               # 4 + 1 + 1 + 1 + 1 and 1 + 4 + 1 + 1 + 1 are the same
    check(amount, coins)
    ways = [1] + [0] * amount
    for coin in coins:                  # coin by coin, as with the bag
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]

def rows(amount, coins):                # here they are different
    check(amount, coins)
    ways = [1] + [0] * amount
    for a in range(1, amount + 1):      # amount by amount, as on the strip
        for coin in coins:
            if coin <= a:
                ways[a] += ways[a - coin]
    return ways[amount]

if __name__ == "__main__":
    print("8 as a heap of coins:", heaps(8, (1, 4, 6)), "ways")
    print("8 as a row of coins: ", rows(8, (1, 4, 6)), "ways")
