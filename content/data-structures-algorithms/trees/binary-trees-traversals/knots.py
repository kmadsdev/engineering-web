# How long must the rope be? The height of four kinds of trees. python3 knots.py
import math, random
random.seed(19)

def inserted(n):                                 # a search tree without balancing, keys in random order
    order = list(range(n)); random.shuffle(order)            # order[key] = when it came
    return height_of(order)

def height_of(time):                             # the tree in which the earliest key of each range is the root
    n, stack, left, right = len(time), [], [-1] * len(time), [-1] * len(time)
    for i in range(n):
        last = -1
        while stack and time[stack[-1]] > time[i]:
            last = stack.pop()
        left[i] = last
        if stack: right[stack[-1]] = i
        stack.append(i)
    return measure(stack[0], left, right)

def measure(root, left, right):
    level, height = [root], 0
    while level:
        height += 1
        level = [c for i in level for c in (left[i], right[i]) if c >= 0]
    return height

def any_shape(n):                                # every shape equally likely (Remy, 1985)
    links, parent_of = [0], [0]                  # links[s] = node in slot s; nodes: odd = chamber, even = missing passage
    for k in range(1, n + 1):
        slot = random.randrange(2 * k - 1)
        old = links[slot]
        side = random.randrange(2)
        links[slot] = 2 * k - 1                  # the new chamber takes the place, its slots are 2k - 1 and 2k
        links += [old, 2 * k] if side == 0 else [2 * k, old]
    left = [0] * (n + 1); right = [0] * (n + 1)
    name = lambda node: (node + 1) // 2 if node % 2 else -1
    for k in range(1, n + 1):
        left[k], right[k] = name(links[2 * k - 1]), name(links[2 * k])
    return measure(name(links[0]), left, right)

if __name__ == "__main__":
    print("   chambers  perfect  random keys  any shape   corridor")
    for n, tries in ((10, 400), (100, 200), (1000, 80), (10_000, 40), (100_000, 10)):
        a = sum(inserted(n) for _ in range(tries)) / tries
        b = sum(any_shape(n) for _ in range(tries)) / tries
        print(f"{n:>11,} {math.ceil(math.log2(n + 1)):>8} {a:>12.0f} {b:>10,.0f} {n:>10,}")
    formula = 2 * math.sqrt(math.pi * 1e6)       # Flajolet and Odlyzko: 2 x sqrt(pi x n) for large n
    a = sum(inserted(1_000_000) for _ in range(2)) / 2
    print(f"  1,000,000 {20:>8} {a:>12.0f} {formula:>10,.0f}  1,000,000   (any shape: by formula)")
