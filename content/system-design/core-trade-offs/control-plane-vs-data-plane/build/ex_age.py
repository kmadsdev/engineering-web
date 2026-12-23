"""Exercise 2: each entry says how long it may be used without the control plane. Run: python3 ex_age.py"""

table = {"/cart": ("cart-v2", None),                     # None: the last good entry is better than none
         "/test-errors": ("break-one-in-ten", 60),       # an experiment ends after a minute without news
         "/partner": ("partner-api", 3600)}              # an entry pass must be confirmed each hour


def answer(path, age):
    pool, good_for = table.get(path, (None, None))
    if pool is None:
        return "404"
    if good_for is not None and age > good_for:
        return "expired"
    return pool


for age, name in [(10, "10 s"), (600, "10 min"), (7200, "2 h")]:
    print(f"{name:>7} without news:", ", ".join(f"{p} {answer(p, age)}" for p in table))
assert answer("/cart", 10**6) == "cart-v2" and answer("/partner", 3601) == "expired"
