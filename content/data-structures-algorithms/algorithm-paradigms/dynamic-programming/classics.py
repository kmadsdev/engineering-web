# Four classic tables. python3 classics.py words, or rising, brackets, stalls, tour
import sys
from bisect import bisect_left

def grid(a, b):                             # distance between two words, the whole table
    table = [list(range(len(b) + 1))]
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(table[-1][j] + 1, row[-1] + 1, table[-1][j - 1] + (x != y)))
        table.append(row)
    return table

def edits(a, b):                            # the way back: what to do with a, from left to right
    table, i, j, steps = grid(a, b), len(a), len(b), []
    while i or j:
        if i and j and table[i][j] == table[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            i, j = i - 1, j - 1
            steps.append(f"keep {a[i]}" if a[i] == b[j] else f"{a[i]} becomes {b[j]}")
        elif i and table[i][j] == table[i - 1][j] + 1:
            i -= 1
            steps.append(f"drop {a[i]}")
        else:
            j -= 1
            steps.append(f"add {b[j]}")
    return steps[::-1]

def rising(prices):                         # longest rising choice, n^2: which one came before?
    best, before = [1] * len(prices), [None] * len(prices)
    for i in range(len(prices)):
        for j in range(i):
            if prices[j] < prices[i] and best[j] + 1 > best[i]:
                best[i], before[i] = best[j] + 1, j
    i, way = max(range(len(prices)), key=best.__getitem__, default=None), []
    while i is not None:
        way.append(prices[i])
        i = before[i]
    return best, way[::-1]

def endings(prices):                        # the same length in n log n: the smallest last number of each length
    ends, rows = [], []
    for price in prices:
        at = bisect_left(ends, price)
        ends[at:at + 1] = [price]
        rows.append(list(ends))
    return rows

def brackets(sizes):                        # cheapest order for a chain of tables: sizes [10, 100, 5, 50] are 3 of them
    n = len(sizes) - 1
    cost = {(i, i): (0, str(i + 1)) for i in range(n)}
    for length in range(2, n + 1):          # short stretches first
        for i in range(n - length + 1):
            j = i + length - 1
            cost[i, j] = min((cost[i, k][0] + cost[k + 1, j][0] + sizes[i] * sizes[k + 1] * sizes[j + 1],
                              f"({cost[i, k][1]} {cost[k + 1, j][1]})") for k in range(i, j))
    return cost[0, n - 1]

def stalls(tree, worth, root):              # best sum without two neighbors: (with this one, without it)
    take, leave = worth[root], 0
    for child in tree.get(root, []):
        child_take, child_leave = stalls(tree, worth, child)
        take, leave = take + child_leave, leave + max(child_take, child_leave)
    return take, leave

def tour(minutes):                          # shortest round trip from village 0 through all: Held and Karp
    n = len(minutes)
    if n < 2:
        return 0, [0]
    best = {(1 << v, v): (minutes[0][v], 0) for v in range(1, n)}       # (who was visited, where now)
    for been in range(2, 1 << n, 2):
        for v in range(1, n):
            if been >> v & 1 and been != 1 << v:
                less = been ^ 1 << v
                best[been, v] = min((best[less, u][0] + minutes[u][v], u) for u in range(1, n) if less >> u & 1)
    been = (1 << n) - 2
    total, v = min((best[been, v][0] + minutes[v][0], v) for v in range(1, n))
    way = [0]                               # read from the end, so we come home first
    while v:
        way.append(v)
        been, v = been ^ 1 << v, best[been, v][1]
    return total, [0] + way[::-1]

PRICES = [5, 2, 8, 6, 3, 6, 9, 1]
TREE, WORTH = {"Quay": ["Well", "Mill"], "Well": ["Church", "Gate"], "Mill": ["Bridge"]}, \
    {"Quay": 9, "Well": 6, "Mill": 4, "Church": 5, "Gate": 4, "Bridge": 7}
ROADS = [[0, 9, 11, 2, 3], [9, 0, 3, 7, 10], [11, 3, 0, 9, 13], [2, 7, 9, 0, 5], [3, 10, 13, 5, 0]]

if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) == 2 else ""
    if word == "words":
        print("     " + "  ".join("-pearl"))
        for letter, row in zip("-perla", grid("perla", "pearl")):
            print(letter, *(f"{x:2}" for x in row))
        print("; ".join(edits("perla", "pearl")))
    elif word == "rising":
        for price, row in zip(PRICES, endings(PRICES)):
            print(f"price {price}: best endings {row}")
        print("one longest row:", rising(PRICES)[1])
    elif word == "brackets":
        print("%s multiplications with %s" % brackets([10, 100, 5, 50]))
    elif word == "stalls":
        print("with the root %d, without it %d" % stalls(TREE, WORTH, "Quay"))
    elif word == "tour":
        total, way = tour(ROADS)
        print(total, "minutes:", " ".join(map(str, way)))
    else:
        sys.exit("python3 classics.py words, or rising, brackets, stalls, tour")
