# Who gets this message? A list that is read to its end, against a tree of words. Run: python3 match.py
import random, time

A, B, C = 100, 20, 100                                    # words at each place: 200,000 possible subjects

def patterns(n, rng):                                     # 1 in 10 has a star at one of its three places
    found = set()
    while len(found) < n:
        p = [f"a{rng.randrange(A)}", f"b{rng.randrange(B)}", f"c{rng.randrange(C)}"]
        if rng.random() < 0.1:
            p[rng.randrange(3)] = "*"
        found.add(tuple(p))
    return sorted(found)

def by_list(subs, subject):
    a, b, c = subject
    return [p for p in subs if p[0] in ("*", a) and p[1] in ("*", b) and p[2] in ("*", c)]

def grow(subs):
    root = {}
    for p in subs:
        node = root
        for word in p:
            node = node.setdefault(word, {})
        node[None] = p                                    # a pattern ends here
    return root

def by_tree(root, subject):
    nodes = [root]
    for word in subject:
        nodes = [n[w] for n in nodes for w in (word, "*") if w in n]
    return [n[None] for n in nodes if None in n]

def visited(root, subject):
    nodes, count = [root], 1
    for word in subject:
        nodes = [n[w] for n in nodes for w in (word, "*") if w in n]
        count += len(nodes)
    return count

def fastest(run, subjects, rounds=5):
    best = float("inf")
    for _ in range(rounds):
        start = time.perf_counter()
        for subject in subjects:
            run(subject)
        best = min(best, time.perf_counter() - start)
    return best / len(subjects) * 1e6

if __name__ == "__main__":
    rng = random.Random(77)
    print("subscriptions   list, us   tree, us   nodes seen, most   boxes found, mean")
    for n in (1, 10, 100, 1_000, 10_000, 100_000):
        subs = patterns(n, rng)
        root = grow(subs)
        subjects = [(f"a{rng.randrange(A)}", f"b{rng.randrange(B)}", f"c{rng.randrange(C)}") for _ in range(2_000)]
        few = subjects[:max(20, 200_000 // n)] if n > 100 else subjects
        for s in few[:50]:
            assert sorted(by_list(subs, s)) == sorted(by_tree(root, s))
        most = max(visited(root, s) for s in subjects)
        mean = sum(len(by_tree(root, s)) for s in subjects) / len(subjects)
        assert most <= 15                                 # 1 + 2 + 4 + 8
        print(f"{n:13,}  {fastest(lambda s: by_list(subs, s), few):9.2f}  {fastest(lambda s: by_tree(root, s), subjects):9.2f}"
              f"  {most:17}  {mean:18.2f}")
