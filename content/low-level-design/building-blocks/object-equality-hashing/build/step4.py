"""A checker: hand it some values of any class, and it tries every promise of equality."""
from itertools import product

STRANGERS = [None, 0, "db1", object()]


def try_hash(value):
    try:
        return hash(value)
    except Exception:
        return None                        # can't be a key at all


def fields(value):                         # their names, wherever the class keeps them
    names = list(getattr(value, "__dict__", {}))
    for kind in type(value).__mro__:
        slots = kind.__dict__.get("__slots__", ())
        for name in [slots] if isinstance(slots, str) else slots:
            private = name.startswith("__") and not name.endswith("__")
            names.append(f"_{kind.__name__.lstrip('_')}{name}" if private else name)
    return {name: getattr(value, name) for name in names if hasattr(value, name)}


def broken_promises(values):
    broken = {}                            # promise -> the first example that breaks it

    def note(promise, *example):
        broken.setdefault(promise, " , ".join(map(repr, example)))

    def same(a, b):                        # a == b, and a crash is a finding too
        try:
            return bool(a == b)
        except Exception as error:
            note(f"answers everybody ({type(error).__name__})", a, b)
            return False

    for a in values:
        if not same(a, a):
            note("equal to itself", a)
        for stranger in STRANGERS:
            if same(a, stranger) and stranger is None and a is not None:
                note("nothing else equals None", a)
    for a, b in product(values, repeat=2):
        if same(a, b) != same(b, a):
            note("equal both ways", a, b)
        if same(a, b) != same(a, b):
            note("same answer twice", a, b)
        if same(a, b) and try_hash(a) != try_hash(b):
            note("equal things, equal hashes", a, b)
    for a, b, c in product(values, repeat=3):
        if same(a, b) and same(b, c) and not same(a, c):
            note("equal over a third", a, b, c)

    for a, b in product(values, repeat=2):     # last, because it changes the values
        mine = fields(a)
        for field, new in fields(b).items():
            before, name = try_hash(a), repr(a)
            try:
                old = mine[field]
                setattr(a, field, new)
            except Exception:
                continue                   # not there, or it can't be changed: good
            if try_hash(a) != before:
                broken.setdefault("the hash stays", f"{name} , {field} = {new!r}")
            if same(a, b) and try_hash(a) != try_hash(b):
                note("equal things, equal hashes", a, b)
            setattr(a, field, old)
    return broken


def report(name, values):
    broken = broken_promises(values)
    print(f"{name}: {'every promise kept' if not broken else ''}")
    for promise, example in broken.items():
        print(f"  BROKEN  {promise:<36}{example}")


if __name__ == "__main__":
    import step1
    import step3
    for module in (step1, step3):
        E = module.Endpoint
        report(f"Endpoint of {module.__name__}", [E("db1", 5432), E("db1", 5432), E("db1", 5433), E("db2", 5432)])
    report("numbers", [0.0, -0.0, 1, 1.0, True, 2])
    report("not a number", [float("nan"), 1.0])
