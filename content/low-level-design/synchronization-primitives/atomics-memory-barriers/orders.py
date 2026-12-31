# Plays every order that the words allow, on three machines.   python3 orders.py last | board
import sys
# A step: thread, kind (R read, W write, U both, F fence), place, word, what it does
def before(a, b, between, machine, late):
    """Must step a be over before step b of the same thread starts?"""
    if machine == "one by one" or a[2] == b[2]: return True
    if a[1] == "F" or b[1] == "F": return False                         # fences bind their neighbors, below
    reads, writes = a[1] in "RU", b[1] in "WU"
    if machine == "x86-64": return not (a[1] == "W" and b[1] == "R")    # only a write may wait in the core
    if late(a, b): return True                                          # b writes only if a says so
    if a[3] in ("acquire", "both") and reads: return True
    if b[3] in ("release", "both") and writes: return True
    return any(f == "acquire" and reads or f == "release" and writes for f in between)

def play(threads, start, machine, verdict, late):
    need = {}
    for t, steps in enumerate(threads):
        for j, b in enumerate(steps):
            need[t, j] = [(t, i) for i in range(j) if before(steps[i], b, [s[3] for s in steps[i:j] if s[1] == "F"], machine, late)]
    todo, seen, found = [(frozenset(), start)], set(), set()
    while todo:
        done, memory = state = todo.pop()
        if state in seen: continue
        seen.add(state)
        if len(done) == len(need): found.add(verdict(dict(memory)))
        for t, j in need:
            if (t, j) not in done and all(n in done for n in need[t, j]):
                m = dict(memory); threads[t][j][4](m)
                todo.append((done | {(t, j)}, tuple(sorted(m.items()))))
    return found

def last(word, look):                           # Kerem's iron and his mark, then Dorota's mark, her look, her handover
    def mark(who):
        def step(m): m[who] = m["inside"]; m["inside"] -= 1
        return step
    def see(m): m["seen"] = m["table"]
    def give(m):
        if m["D"] == 1: m["table"] = "next"
    kerem = [("K", "W", "table", "relaxed", lambda m: m.update(table="clean")), ("K", "U", "inside", word, mark("K"))]
    dorota = [("D", "U", "inside", word, mark("D")), ("D", "F", "", look, lambda m: None),
              ("D", "R", "table", "relaxed", see), ("D", "W", "table", "relaxed", give)]
    def verdict(m):
        if m["D"] != 1: return "fine"           # Kerem was the last: his table, his look
        return "late write" if m["table"] != "next" else "old look" if m["seen"] != "clean" else "fine"
    return (kerem, dorota), dict(inside=2, table="hot", seen="", D=0, K=0), verdict, lambda a, b: a[1] == "U" and b[1] == "W"

def board(mistake):                             # the sequence lock: two words, one writer, one reader
    def put(**new): return lambda m: m.update(new)
    def take(name, place): return lambda m: m.update({name: m[place]})
    fence = lambda who, word, wrong: [(who, "F", "", "relaxed" if mistake == wrong else word, lambda m: None)]
    writer = [("W", "W", "number", "relaxed", put(number=1))] + fence("W", "release", 3) + [
        ("W", "W", "a", "relaxed", put(a=1)), ("W", "W", "b", "relaxed", put(b=1)),
        ("W", "W", "number", "relaxed" if mistake == 4 else "release", put(number=2))]
    reader = [("R", "R", "number", "acquire", take("first", "number")), ("R", "R", "a", "relaxed", take("x", "a")),
              ("R", "R", "b", "relaxed", take("y", "b"))] + fence("R", "acquire", 2) + [
              ("R", "R", "number", "relaxed", take("second", "number"))]
    def verdict(m):
        kept = m["first"] % 2 == 0 and (mistake == 1 or m["first"] == m["second"])
        return "mixed copy" if kept and m["x"] != m["y"] else "fine"
    return (writer, reader), dict(number=0, a=0, b=0, x=0, y=0, first=0, second=0), verdict, lambda a, b: False

CASES = {"last": [("release, then a fence", last("release", "acquire")), ("acq_rel", last("both", "")), ("release alone", last("release", "")),
                  ("acquire alone", last("acquire", "")), ("relaxed", last("relaxed", ""))],
         "board": [(name, board(i)) for i, name in enumerate(("as in step4.c", "1 no second look", "2 no fence before it",
                                                              "3 no fence behind odd", "4 even number relaxed"))]}
MACHINES = ("one by one", "x86-64", "free (ARM)")
if __name__ == "__main__":
    if sys.argv[1:] not in (["last"], ["board"]): sys.exit("say last or board")
    print(f"{'':30}" + "".join(f"{m:24}" for m in MACHINES).rstrip())
    for name, (threads, start, verdict, late) in CASES[sys.argv[1]]:
        cells = []
        for machine in MACHINES:
            found = play(threads, tuple(sorted(start.items())), machine, verdict, late)
            cells.append(", ".join(sorted(found - {"fine"})) or "always fine")
        print(f"{name:30}" + "".join(f"{c:24}" for c in cells).rstrip())
        if name in ("release, then a fence", "acq_rel", "as in step4.c"): assert cells == ["always fine"] * 3
