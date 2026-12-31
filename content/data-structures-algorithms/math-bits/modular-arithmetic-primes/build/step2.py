"""Step 2: the inverse, the step that undoes a multiplication."""

def inverse(a, n):
    """The x between 0 and n with a * x % n == 1."""
    if n < 2:
        raise ValueError("a clock needs at least 2 places")
    old, new = n, a % n
    x_old, x_new = 0, 1                 # always true: a * x_new leaves the remainder new
    while new:
        times = old // new
        old, new = new, old - times * new
        x_old, x_new = x_new, x_old - times * x_new
    if old != 1:
        raise ValueError(f"{a} has no inverse on {n} places, both are divisible by {old}")
    return x_old % n

if __name__ == "__main__":
    assert inverse(3, 13) == 9 and inverse(37, 101) == 71
    print("13 seats:", {a: inverse(a, 13) for a in range(1, 13)})
    for a, n in ((37, 101), (4, 12)):
        try:
            print(f"inverse of {a} on {n} places: {inverse(a, n)}")
        except ValueError as problem:
            print("refused:", problem)
