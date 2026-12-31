"""Step 3: a power by squaring."""

def power(base, exponent, n, show=False):
    """base ** exponent % n, without ever holding a large number."""
    if exponent < 0 or n < 1:
        raise ValueError("needs an exponent from 0 and a clock from 1")
    result, square, worth = 1 % n, base % n, 1
    while exponent:
        if exponent % 2:                # the last binary digit is 1: this square is needed
            result = result * square % n
        if show:
            print(f"{base}^{worth:<3} leaves {square:3}   {'take it' if exponent % 2 else 'skip   '}   result {result:3}")
        square = square * square % n
        exponent, worth = exponent // 2, worth * 2
    return result

if __name__ == "__main__":
    print("3^100 on 101 places:", power(3, 100, 101, show=True))
    assert all(power(a, b, n) == a ** b % n for a in range(30) for b in range(30) for n in range(1, 30))
