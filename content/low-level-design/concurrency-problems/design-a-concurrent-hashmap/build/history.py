"""Is there an order of all calls that explains every answer?
python3 history.py example | good | blind | gap        (the last three start History.java)"""
import subprocess, sys

def answer(state, call):
    """What a correct map says, and what it holds afterwards. state: a dict that's never changed."""
    kind, key, val = call[:3]
    old = state.get(key)
    if kind == "get" or (kind == "absent" and old is not None):
        return old, state
    rest = {k: v for k, v in state.items() if k != key}
    return old, rest if kind == "remove" else {**rest, key: val}

def explain(calls):
    """An order as a list of calls, or None. A call: (kind, key, value, heard, from, to)."""
    seen = set()
    def go(rest, state, order):
        if not rest:
            return order
        mark = (frozenset(rest), frozenset(state.items()))
        if mark in seen:
            return None
        seen.add(mark)
        first_end = min(calls[i][5] for i in rest)
        for i in rest:
            if calls[i][4] > first_end:          # another call was already over: it comes first
                continue
            heard, after = answer(state, calls[i])
            if heard == calls[i][3]:
                found = go([j for j in rest if j != i], after, order + [calls[i]])
                if found is not None:
                    return found
        return None
    return go(list(range(len(calls))), {}, [])

def read(line):
    calls = []
    for part in filter(None, line.strip().split(";")):
        kind, key, val, heard, start, end = part.split()
        calls.append((kind, int(key), int(val), None if heard == "null" else int(heard), int(start), int(end)))
    return calls

def show(name, calls):
    order = explain(calls)
    print(name + ":", "no order explains it" if order is None
          else " -> ".join("%s(%d) = %s" % (c[0], c[1], c[3]) for c in order))

if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) == 2 else ""
    if kind == "example":
        # Nilo hangs up 19 (value 1) from time 1 to 6. Zofia looks for it at 2 to 3 and again at 4 to 5.
        show("first there, then not", [("put", 19, 1, None, 1, 6), ("get", 19, 0, 1, 2, 3), ("get", 19, 0, None, 4, 5)])
        show("first not, then there", [("put", 19, 1, None, 1, 6), ("get", 19, 0, None, 2, 3), ("get", 19, 0, 1, 4, 5)])
        show("two children are told that hook 19 was empty", [("absent", 19, 1, None, 1, 4), ("absent", 19, 2, None, 2, 3)])
    elif kind in ("good", "blind", "gap"):
        out = subprocess.run([sys.executable, "java.py", "History", kind], capture_output=True, text=True, timeout=100)
        if out.returncode:
            sys.exit(out.stderr)
        runs = [read(line) for line in out.stdout.splitlines()]
        bad = sum(explain(calls) is None for calls in runs)
        print("%s: %d runs, at most %d calls in one run" % (kind, len(runs), max(map(len, runs))))
        print("every run has an order that explains it" if bad == 0 else "some runs have no order: the map is wrong")
        print("runs without an order:", bad, file=sys.stderr)
    else:
        sys.exit(__doc__)
