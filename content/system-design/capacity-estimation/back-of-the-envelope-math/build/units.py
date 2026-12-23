"""Step 2: numbers that carry their unit. Run: python3 units.py"""
class Q:
    """Q(10, open=1, user=-1) is 10 opens per user."""
    def __init__(self, n, **unit):
        self.n, self.unit = n, {u: p for u, p in unit.items() if p}

    def __mul__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        names = {**self.unit, **other.unit}
        return Q(self.n * other.n, **{u: self.unit.get(u, 0) + other.unit.get(u, 0) for u in names})

    def __truediv__(self, other):
        other = other if isinstance(other, Q) else Q(other)
        return self * Q(1 / other.n, **{u: -p for u, p in other.unit.items()})

    def __add__(self, other):
        if self.unit != other.unit:
            raise TypeError(f"can't add {self} and {other}")
        return Q(self.n + other.n, **self.unit)

    def __repr__(self):
        top = " ".join(u for u, p in self.unit.items() if p > 0)
        low = " ".join(u for u, p in self.unit.items() if p < 0)
        number = f"{self.n:,.0f}" if self.n >= 100 else f"{self.n:.3g}"
        return f"{number} {top}" + (f" per {low}" if low else "")

if __name__ == "__main__":
    users = Q(50e6, user=1, day=-1)                # 50 M different people each day
    opens = Q(10, open=1, user=-1)
    day = Q(86400, second=1, day=-1)
    work = Q(0.005, cpu_second=1, open=-1)
    rate = users * opens / day
    print("rate:", rate)
    print("at the peak:", rate * 2.94)
    print("work:", rate * 2.94 * work)             # CPU seconds per second = busy vCPUs
    print("day the wrong way round:", users * opens * day)
    print("seconds and bytes:", end=" ")
    try:
        Q(5, second=1) + Q(40000, byte=1)
    except TypeError as error:
        print("refused,", error)
