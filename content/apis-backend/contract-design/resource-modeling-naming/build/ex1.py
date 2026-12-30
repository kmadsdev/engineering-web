"""Exercise 1: a sixth rule, for words that only the builders know. Run: python3 ex1.py"""
import re, step4

INSIDE = r"^(tbl|fk|is_del|tmp)_|_(flag|fk|v\d+)$"

def lint(thing, path=""):
    yield from step4.lint(thing, path)
    for name in thing:
        if re.search(INSIDE, name):
            yield path + name, "a word from your own workshop"

for name, complaint in lint({"id": "ord_7Q2M9KX4", "fk_customer": "cus_51", "gift_flag": True, "address_v2": "Larch Lane 7"}):
    print(f"{name:<12} {complaint}")
