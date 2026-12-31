"""Which rules feed everybody at a table with 30 seats?"""
from step1 import gcd, served

rules = [r for r in range(1, 30) if len(served(30, r)) == 30]
assert rules == [r for r in range(1, 30) if gcd(30, r) == 1]
print(len(rules), "rules:", *rules)
