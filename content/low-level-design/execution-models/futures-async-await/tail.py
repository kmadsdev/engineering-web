# How often a page is slow whose parts are each slow once in a hundred times. Run: python3 tail.py
import random

SLOW, PAGES = 0.01, 20000
random.seed(42)
formula = lambda n: 1 - (1 - SLOW) ** n
assert abs(formula(40) - 0.331) < 0.0005 and abs(formula(100) - 0.634) < 0.0005
print("parts  formula  simulated")
for parts in 1, 3, 10, 20, 40, 69, 100, 200:
    slow = sum(any(random.random() < SLOW for _ in range(parts)) for _ in range(PAGES))
    print(f"{parts:5}  {100 * formula(parts):5.1f} %  {100 * slow / PAGES:5.1f} %")
    assert abs(slow / PAGES - formula(parts)) < 0.015
