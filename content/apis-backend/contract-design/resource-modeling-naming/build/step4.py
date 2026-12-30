"""Step 4: a program that reads an example answer and finds bad names. Run: python3 step4.py"""
import re

UNITS = r"_(g|kg|mm|cm|ms|seconds|minutes|days|bytes|percent)$"
NEEDS_UNIT = r"(weight|size|length|delay|timeout|duration|delivery_time)$"
MONEY = r"(^|_)(total|amount|price|fee)$"

def lint(thing, path=""):
    for name, value in thing.items():
        here, number = path + name, isinstance(value, (int, float)) and not isinstance(value, bool)
        if name == "id" and number:
            yield here, "a number as id: anybody can count and guess"
        if re.search(NEEDS_UNIT, name) and number and not re.search(UNITS, name):
            yield here, f"{value} what? Put the unit into the name"
        if re.search(MONEY, name) and "currency" not in thing:
            yield here, "money without a currency beside it"
        if re.match(r"(not|no|disable|hide)_", name) and isinstance(value, bool):
            yield here, "a no in the name: false then means yes"
        if re.search(r"[A-Z]", name):
            yield here, "written unlike its neighbors, which use small_letters"
        for child in value if isinstance(value, list) else [value]:
            if isinstance(child, dict):
                yield from lint(child, here + ".")

BAD = {"id": 4118, "createdAt": "2016-03-14T09:26:53Z", "no_tax": False,
       "delivery_time": 3, "shipping": {"fee": 490}}
GOOD = {"id": "ord_7Q2M9KX4", "created_at": "2016-03-14T09:26:53Z", "tax_included": True,
        "delivery_days": 3, "shipping": {"fee": 490, "currency": "EUR"}}

if __name__ == "__main__":
    for name, complaint in lint(BAD):
        print(f"{name:<14} {complaint}")
    assert len(list(lint(BAD))) == 5 and not list(lint(GOOD))
    print("the repaired order:", len(list(lint(GOOD))), "complaints")
