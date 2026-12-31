"""One gcd per key instead of one per pair. Run: python3 batch.py"""
from math import gcd, prod

keys = {"router A": 221, "router B": 299, "another": 589}
product = prod(keys.values())
print("all keys multiplied:", f"{product:,}")
for name, n in keys.items():
    rest = product % (n * n)                     # modulo the square: modulo n it would be 0 for every key
    others = rest // n                           # the product of all the other keys, on n places
    assert rest % n == 0 and others == product // n % n
    print(f"{name:9} {n}: the others leave {others:3}, gcd {gcd(others, n)}")
