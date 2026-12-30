# Exercise 1: 10.000 Kuwaiti dinars, 1,000 yen and 10.00 euros for three children
from step2 import Money
from step3 import allocate
for text, currency in (("10.000", "KWD"), ("1000", "JPY"), ("10.00", "EUR")):
    parts = allocate(Money.parse(text, currency).minor, [1, 1, 1])
    print(*(Money(p, currency) for p in parts), sep=" | ")
