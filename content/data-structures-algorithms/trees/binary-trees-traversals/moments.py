# (a + b) x c: every moment of one walk, with the rope and the time on REF-M. python3 moments.py
# An arrival loads a node from main memory, 100 ns: each node lies in a cache line of its own. A return finds rope and node in the nearest cache: 2 loads x 4 cycles at 3.7 GHz.
ARRIVE, BACK = 100.0, 2 * 4 / 3.7
TREE = ("×", ("+", ("a", None, None), ("b", None, None)), ("c", None, None))
steps, orders = [], {"before": [], "between": [], "after": []}

def walk(node, rope):
    name, left, right = node
    rope = rope + [name]
    def moment(cost, *what):
        for order in what:
            orders[order].append(name)
        steps.append((cost, name, what, rope))
    if left is None and right is None:
        return moment(ARRIVE, "before", "between", "after")
    moment(ARRIVE, "before")
    walk(left, rope)
    moment(BACK, "between")
    walk(right, rope)
    moment(BACK, "after")

walk(TREE, [])
now = 0.0
print("step  done at  chamber  moment                 rope")
for number, (cost, name, what, rope) in enumerate(steps, 1):
    now += cost
    print(f"{number:>3} {now:>7.0f} ns  {name:<7}  {', '.join(what):<21}  {' '.join(rope)}")
for order, names in orders.items():
    print(f"{order + ':':<9}", *names)

def calculate(keys, values):                     # what a pocket calculator with a stack does
    stack = []
    for key in keys:
        if key in "+×":
            right, left = stack.pop(), stack.pop()
            stack.append(left + right if key == "+" else left * right)
        else:
            stack.append(values[key])
        print(f"  key {key}  stack", *stack)
    return stack.pop()

print("after-order on a calculator, a = 2, b = 3, c = 4")
assert calculate(orders["after"], {"a": 2, "b": 3, "c": 4}) == (2 + 3) * 4 == 20
assert abs(now - (5 * ARRIVE + 4 * BACK)) < 1e-9
