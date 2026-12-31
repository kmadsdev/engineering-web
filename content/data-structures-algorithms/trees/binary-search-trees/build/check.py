# The garden against a plain sorted list: every order of up to 7 names, then every deletion. python3 check.py
import random
from bisect import bisect_left, bisect_right, insort
from itertools import permutations
import step1, step2, step3, step4, step5

def right(root):                                          # every rose against ALL the signs on its way
    todo, seen = [(root, None, None)], 0
    while todo:
        node, low, high = todo.pop()
        if not node: continue
        seen += 1
        assert (low is None or low < node.name) and (high is None or node.name < high), node.name
        assert node.count == 1 + step5.count(node.left) + step5.count(node.right), node.name
        todo += (node.left, low, node.name), (node.right, node.name, high)
    return seen

def same(root, names, questions):                         # every answer of the garden is the list's answer
    assert right(root) == len(names) and list(step2.in_order(root)) == names
    for q in questions:
        i, j = bisect_left(names, q), bisect_right(names, q)
        assert bool(step5.path(root, q) and step5.path(root, q)[-1].name == q) == (i < j)
        assert step2.next_name(root, q) == (names[j] if j < len(names) else None)
        assert step2.previous_name(root, q) == (names[i - 1] if i else None)
        assert step5.rank(root, q) == i and step5.kth(root, i + 1) == (names[i] if i < len(names) else None)
        for last in questions: assert list(step4.between(root, q, last)) == names[i:bisect_left(names, last)]

def grow(order):
    root = None
    for name in order: root = step5.plant(root, name)
    return root

orders = deletions = 0
for n in range(8):
    questions = range(0, 2 * n + 1) if n < 6 else (0, 3, 2 * n)            # names are 1, 3, 5 ...: even ones are missing
    for order in permutations(range(1, 2 * n, 2)):
        orders += 1
        same(grow(order), sorted(order), questions)
        for gone in order:
            deletions += 1
            root = step5.dig_out(grow(order), gone)
            same(root, sorted(set(order) - {gone}), questions if n < 6 else (gone,))
            assert step3.show(step3.dig_out(step1.garden(order), gone)) == step3.show(root)      # step 3 makes the same shape
print(f"{orders:,} orders, {deletions:,} deletions: the same as the list")

dice, root, names = random.Random(20), None, []
for turn in range(30_000):
    name = dice.randrange(400)
    if dice.random() < 0.5:
        root = step5.plant(root, name)
        if name not in names: insort(names, name)
    else:
        root = step5.dig_out(root, name)
        if name in names: names.remove(name)
    if turn % 10 == 0: same(root, names, (name, dice.randrange(-1, 401)))
print(f"30,000 random steps, {len(names)} names left: the same as the list")
