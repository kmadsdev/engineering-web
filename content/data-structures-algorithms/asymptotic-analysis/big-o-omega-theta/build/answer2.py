"""Exercise 2: count the steps of four loops, for n and for 2n."""
def one(n): return sum(1 for i in range(0, n, 2))
def two(n): return sum(1 for i in range(n) for j in range(i, min(i + 5, n)))
def three(n):
    steps = 0
    for i in range(n):
        j = 1
        while j < n:
            j, steps = j * 2, steps + 1
    return steps
def four(n):
    steps, k = 0, n
    while k >= 1:
        steps, k = steps + sum(1 for j in range(k)), k // 2
    return steps
for job in (one, two, three, four):
    a, b = job(1024), job(2048)
    print(f"{job.__name__:<6} {a:>7,} {b:>7,}   x {b / a:.2f}")
