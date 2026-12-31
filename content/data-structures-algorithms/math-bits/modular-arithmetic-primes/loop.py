"""The loop of CVE-2022-0778 with small numbers. Run: python3 loop.py
A port of BN_mod_sqrt from OpenSSL (crypto/bn/bn_sqrt.c), general case: find x with x * x % p == a."""

def inner_before(b, e, p, patience):
    """Before the repair: leaves only at i == e."""
    i, t = 1, b * b % p
    while t != 1:
        i += 1
        if i == e:
            return None, i
        if i > patience:
            return "never", i
        t = t * t % p
    return "found", i

def inner_after(b, e, p, patience):
    """After the repair: for (i = 1; i < e; i++)."""
    t = b
    for i in range(1, e):
        t = t * t % p
        if t == 1:
            return "found", i
    return None, e

def jacobi(a, n):
    """-1 says: a is certainly no square on n places."""
    a, sign = a % n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            sign = -sign if n % 8 in (3, 5) else sign
        a, n = n, a
        sign = -sign if a % 4 == n % 4 == 3 else sign
        a %= n
    return sign if n == 1 else 0

def root(a, p, inner, patience=1000):
    """For p = 1, 9, 17, 25 ... (p - 1 divisible by 8), the case with the loop."""
    y = 2
    while jacobi(y, p) == 1 and y < 82:
        y += 1
    if jacobi(y, p) != -1:
        return "error: p is not prime", 0, []
    q, e = p - 1, 0
    while q % 2 == 0:
        q, e = q // 2, e + 1
    y = pow(y, q, p)
    if y == 1:
        return "error: p is not prime", 0, []
    x = pow(a, (q - 1) // 2, p)
    if x == 0:
        return 0, 0, []                                 # OpenSSL leaves here too: a is 0 on p places
    b, x = a * x * x % p, a * x % p
    history = [(e, b)]
    while b != 1:
        if len(history) > patience:
            return "never", 0, history                  # the outer loop can hang as well
        state, i = inner(b, e, p, patience)
        if state != "found":
            return state or "error: not a square", i, history
        t = pow(y, 2 ** max(e - i - 1, 0), p)
        y = t * t % p
        x, b, e = x * t % p, b * y % p, i
        history.append((e, b))
    return (x if x * x % p == a else "error: not a square"), 0, history

if __name__ == "__main__":
    squares = 0
    for p in (17, 41, 73, 89, 97, 113, 137, 193, 233, 241, 257):
        for a in range(2, p):
            old, new = root(a, p, inner_before)[0], root(a, p, inner_after)[0]
            assert old == new and old != "never"
            assert (type(old) is int) == (pow(a, (p - 1) // 2, p) == 1)
            squares += type(old) is int
    print(f"11 primes, every a: {squares} roots found, before = after, no endless loop")
    bad = [(p, a) for p in range(9, 1500, 8) if any(p % q == 0 for q in range(3, int(p ** .5) + 1, 2))
           for a in range(2, p) if root(a, p, inner_before)[0] == "never"]
    p, a = next((p, a) for p, a in bad if root(a, p, inner_before)[1])
    print(f"composite p below 1,500 that hang: {sorted({p for p, a in bad})}")
    state, i, history = root(a, p, inner_before)
    print(f"p = {p}, a = {a}")
    for turn, (e, b) in enumerate(history):
        print(f"  outer loop, turn {turn + 1}: e = {e}, b = {b}")
    e, t, seen = history[-1][0], history[-1][1], []
    for step in range(1, 7):
        t = t * t % p
        seen.append(f"i = {step}: t = {t}")
    print("  inner loop: " + ", ".join(seen), "...")
    print(f"before the repair: {state} ends (stopped by hand at i = {i}, while e = {e})")
    print(f"after the repair:  {root(a, p, inner_after)[0]}")
