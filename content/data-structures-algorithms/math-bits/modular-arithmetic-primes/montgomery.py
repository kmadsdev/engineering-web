"""Montgomery's remainder with small numbers. Run: python3 montgomery.py"""
n, R = 101, 128                                  # n odd, R the next power of two
helper = pow(-n, -1, R)                          # computed once per n: n * helper leaves R - 1

def reduce(t):
    """t / R on n places, for t below n * R, without dividing by n."""
    m = (t % R) * helper % R                     # % 128 keeps the last 7 bits
    u = (t + m * n) // R                         # // 128 moves 7 bits to the right, nothing is lost
    return u - n if u >= n else u

assert n * helper % R == R - 1
assert all((t + (t % R) * helper % R * n) % R == 0 and reduce(t) * R % n == t % n for t in range(n * R))
a, b = 81 * R % n, 54 * R % n                    # into Montgomery's form, once
t = a * b
m = t % R * helper % R
print(f"helper {helper}; 81 becomes {a}, 54 becomes {b}, their product is {t:,}")
print(f"add {m} x {n} = {m * n:,}: {t + m * n:,} = {(t + m * n) // R} x {R}")
print(f"back from the form: {reduce(reduce(t))}, and 81 x 54 % 101 = {81 * 54 % 101}")
