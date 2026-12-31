# How many keys change their node, by the short rule (remainder) and with a list of slots. Run: python3 moved.py
from math import lcm

def short_rule(n, m):               # share of all numbers whose remainder by n and by m differs, counted
    round_ = lcm(n, m)              # after this many numbers both remainders begin again
    return sum(x % n != x % m for x in range(round_)) / round_

def with_list(n, m):                # nobody can do better: the share of the new nodes
    return (m - n) / m

if __name__ == "__main__":
    print("nodes         short rule    list   of 200 GB: short rule    list")
    for n, m in (3, 4), (6, 7), (6, 8), (6, 9), (6, 12), (12, 13), (24, 25), (49, 50), (100, 101):
        a, b = short_rule(n, m), with_list(n, m)
        print(f"{n:3} to {m:3}    {a:8.1%} {b:9.1%}   {200 * a:18.1f} GB {200 * b:5.1f} GB")
        if m == n + 1:
            assert abs(a - n / (n + 1)) < 1e-12     # closed form for one more node
    print(f"64 to  72 partitions: {short_rule(64, 72):.1%},  64 to 128: {short_rule(64, 128):.1%}")
