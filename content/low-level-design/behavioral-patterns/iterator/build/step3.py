# Step 3: every change at every place and every moment, for lists of 0 to 6 names.
# Run: python3 step3.py
from step1 import Walk
from step2 import WAYS, Changed, Register


def by_position(register):
    return Walk(register.names)


def cases():
    """(names, moment, kind, name): after `moment` names, `name` is added or removed."""
    for n in range(7):
        names = [chr(ord("b") + 2 * i) for i in range(n)]           # b d f ..., with room between them
        for moment in range(n + 1):
            for i in range(n + 1):
                yield names, moment, "add", chr(ord("a") + 2 * i)
            for name in names:
                yield names, moment, "remove", name


def play(way, names, moment, kind, name):
    register = Register(names)
    walk, seen, refused, again = way(register), [], False, 0
    for _ in range(moment):
        seen.append(next(walk))
    try:
        getattr(register, kind)(name)
    except PermissionError:
        refused = True
    try:
        seen += walk
    except Changed:
        again, seen = 1, list(way(register))
    if refused:
        getattr(register, kind)(name)
    assert seen == sorted(seen) and set(seen) <= {*names, name}
    stayed = [n for n in names if n in register.names]
    return dict(missing=sum(n not in seen for n in stayed), twice=len(seen) - len(set(seen)),
                again=again, refused=refused, new_unseen=kind == "add" and name not in seen,
                gone_but_seen=kind == "remove" and name in seen)


if __name__ == "__main__":
    all_cases = list(cases())
    print(f"{len(all_cases)} changes: {sum(c[2] == 'add' for c in all_cases)} added, "
          f"{sum(c[2] == 'remove' for c in all_cases)} removed")
    print(f"{'':13}{'missing':>8}{'twice':>7}{'again':>7}{'refused':>9}{'new, unseen':>13}{'gone, seen':>12}")
    for way in [by_position] + WAYS:
        total = {}
        for case in all_cases:
            for key, value in play(way, *case).items():
                total[key] = total.get(key, 0) + value
        print(f"{way.__name__:13}{total['missing']:8}{total['twice']:7}{total['again']:7}{total['refused']:9}"
              f"{total['new_unseen']:13}{total['gone_but_seen']:12}")
        if way is by_position:
            assert total["missing"] == sum(n * (n - 1) // 2 for n in range(7)) == 35
            assert total["twice"] == sum(n * (n + 1) // 2 for n in range(7)) == 56
        else:
            assert total["missing"] == total["twice"] == 0
