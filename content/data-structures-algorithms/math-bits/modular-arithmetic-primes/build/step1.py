"""Step 1: the round table. Who gets the bowl?"""

def served(seats, rule):
    """The seats that get the bowl, in order, starting at seat 0."""
    got, seat = [], 0
    while seat not in got:
        got.append(seat)
        seat = (seat + rule) % seats
    return got

def gcd(a, b):
    """Euclid: the largest number that divides both."""
    while b:
        a, b = b, a % b
    return abs(a)

if __name__ == "__main__":
    for seats in (12, 13):
        for rule in range(1, seats):
            got = served(seats, rule)
            assert len(got) == seats // gcd(seats, rule)
            print(f"{seats} seats, rule {rule:2}: {len(got):2} fed   {' '.join(map(str, got))}")
