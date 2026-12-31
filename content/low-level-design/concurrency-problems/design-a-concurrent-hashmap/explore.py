"""Every order of steps in which one call can meet one move. Run it with: python3 explore.py
A row of 2 hooks becomes one of 4. Hook 0 is empty, on hook 1 hangs jacket 1."""

class Bin:                                   # a list of nodes. The object itself stands for the first node
    def __init__(self, keys): self.keys, self.locked = list(keys), False

SIGN = "moved"

class World:
    def __init__(self):
        self.old, self.new, self.table = [None, Bin([1])], [None] * 4, None
        self.table = self.old

def lock(b):
    yield b                                  # may only go on while nobody holds b
    b.locked = True

def put(w, key, mistake):
    tab = w.table
    while True:
        i = key % len(tab)
        yield
        b = tab[i]
        if b is None:
            yield
            if tab[i] is None:               # compare-and-swap: look and write in one step
                tab[i] = Bin([key])
                return
        elif b is SIGN:
            tab = w.new
        else:
            yield from lock(b)
            yield
            if tab[i] is b or mistake == "no second look":
                yield
                b.keys.append(key)
                b.locked = False
                return
            b.locked = False

def get(w, key, mistake):
    tab = w.table
    while True:
        yield
        b = tab[key % len(tab)]
        if b is SIGN and mistake != "reader takes a sign for empty":
            tab = w.new
            continue
        yield
        return b is not None and b is not SIGN and key in b.keys

def move(w, mistake):
    for i in (1, 0):
        while True:
            yield
            b = w.old[i]
            if b is None:
                yield
                if w.old[i] is None or mistake == "sign without compare-and-swap":
                    w.old[i] = SIGN
                    break
                continue
            yield from lock(b)
            yield
            keys = list(b.keys)
            if mistake == "sign before the lists":
                yield
                w.old[i] = SIGN
            for j in (i, i + 2):
                yield
                w.new[j] = Bin(k for k in keys if k % 4 == j) if any(k % 4 == j for k in keys) else None
            yield
            w.old[i] = SIGN
            b.locked = False
            break
    yield
    w.table = w.new

def play(order, call, key, mistake):
    """Plays the steps in this order. Returns who can go on, or whether everything is right at the end."""
    w = World()
    runs = [call(w, key, mistake), move(w, mistake)]
    waits, heard = [next(r) for r in runs], None
    alive = [True, True]
    for who in order:
        try:
            waits[who] = runs[who].send(None)
        except StopIteration as end:
            alive[who] = False
            if who == 0: heard = end.value
    ready = [t for t in (0, 1) if alive[t] and not (waits[t] and waits[t].locked)]
    if any(alive):
        return ready, None
    there = {k for b in w.table if isinstance(b, Bin) for k in b.keys}
    return [], heard if call is get else there == {1, key}

def explore(call, key, mistake):
    orders = wrong = 0
    todo = [()]
    while todo:
        order = todo.pop()
        ready, right = play(order, call, key, mistake)
        if ready:
            todo += [order + (t,) for t in ready]
        else:
            assert right is not None, "stuck: everybody waits"
            orders += 1
            wrong += not right
    return orders, wrong

if __name__ == "__main__":
    print("%-32s %18s %18s %18s" % ("wrong / all orders", "put(3), full hook", "put(2), empty hook", "get(1)"))
    for mistake in ("none", "no second look", "sign before the lists", "sign without compare-and-swap",
                    "reader takes a sign for empty"):
        cells = ["%d / %d" % explore(*c, mistake)[::-1] for c in ((put, 3), (put, 2), (get, 1))]
        print("%-32s %18s %18s %18s" % (mistake, *cells))
