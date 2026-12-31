# Exercise 1: five boards. Ferran writes on two. How many must a parent look at?
from step1 import missed

FIVE = ["pool", "school", "bakery", "library", "gym"]
for looked in range(1, 6):
    print(f"written 2, looked at {looked}: {len(missed(FIVE, 2, looked)):2} cases without a common board")
