# The same question again and again: count the calls of fib, and remember the answers. python3 step5.py
def fib(n):                             # returns (answer, calls)
    if n < 2:
        return n, 1
    a, calls_a = fib(n - 1)
    b, calls_b = fib(n - 2)
    return a + b, 1 + calls_a + calls_b

def fib_memo(n, known):                 # known: a notebook with the answers so far
    if n in known:
        return known[n], 1
    if n < 2:
        return n, 1
    a, calls_a = fib_memo(n - 1, known)
    b, calls_b = fib_memo(n - 2, known)
    known[n] = a + b
    return known[n], 1 + calls_a + calls_b

if __name__ == "__main__":
    F = [0, 1]
    while len(F) < 60:
        F.append(F[-1] + F[-2])
    print(" n         fib(n)          calls  calls with a notebook")
    for n in (5, 10, 20, 25, 40, 50):
        answer, few = fib_memo(n, {})
        calls = 2 * F[n + 1] - 1        # the formula, checked by counting where that's quick
        assert n > 25 or fib(n) == (answer, calls)
        assert few == 2 * n - 1
        print(f"{n:2} {answer:14,} {calls:14,} {few:22}")
