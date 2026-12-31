# Break it: 200 roses in the order of the delivery note, out of a hat, and the middle one first. python3 sorted_delivery.py
import random
from step1 import garden

SECONDS = 4.5                                             # to walk to the next rose and read its sign

def levels(root):                                         # how many signs to each rose
    row, found, level = [root] if root else [], [], 0
    while row:
        level += 1
        found += [level] * len(row)
        row = [side for node in row for side in (node.left, node.right) if side]
    return found

def middle_first(names):                                  # the middle, then the middle of each half, and so on
    todo, order = [names], []
    for part in todo:
        if part:
            m = len(part) // 2
            order.append(part[m])
            todo += part[:m], part[m + 1:]
    return order

if __name__ == "__main__":
    note, dice = list(range(1, 201)), random.Random(20)   # 1 = Abraham Darby, 200 = Zéphirine Drouhin
    print("order          farthest rose   its way    signs on average")
    for text, order in ("delivery note", note), ("out of a hat", dice.sample(note, 200)), ("middle first", middle_first(note)):
        found = levels(garden(order))
        minutes, seconds = divmod(max(found) * SECONDS, 60)
        print(f"{text:15}{max(found):5} signs {minutes:7.0f}:{seconds:02.0f} {sum(found) / 200:14.1f}")
    deepest = sorted(max(levels(garden(dice.sample(note, 200)))) for _ in range(2000))
    print(f"2,000 hats: farthest rose {sum(deepest) / 2000:.1f} on average, from {deepest[0]} to {deepest[-1]}")
