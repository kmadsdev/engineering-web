# All lists of one to five listeners, all pairs "listener i throws out listener j while it's being called".
# Run: python3 rules.py     or: python3 rules.py added
import sys

class Entry:
    def __init__(self, k): self.k, self.left, self.next = k, False, None

def play(loop, n, i, act):
    """Runs one round. act(sheet) happens during the call of i. Returns the numbers called, in order."""
    sheet, called = [Entry(k) for k in range(n)], []
    for a, b in zip(sheet, sheet[1:]): a.next = b
    def call(entry):
        called.append(entry.k)
        if entry.k == i and called.count(i) == 1: act(sheet)
        if len(called) > 50: raise RecursionError
    loop(sheet, call)
    return called

def plain(sheet, call):
    for entry in sheet: call(entry)
def backward(sheet, call):
    k = len(sheet) - 1
    while k >= 0:
        call(sheet[k]); k -= 1
def copy(sheet, call):
    for entry in list(sheet): call(entry)
def copy_and_mark(sheet, call):
    for entry in list(sheet):
        if not entry.left: call(entry)
def next_first(sheet, call):                 # a chain: read "next", then call
    entry = sheet[0]
    while entry:
        following = entry.next
        call(entry)
        entry = following
LOOPS = {"plain loop": plain, "from the end": backward, "copy": copy, "copy and mark": copy_and_mark, "chain, next read first": next_first}

def leaves(j):
    def act(sheet):
        entry = next(e for e in sheet if e.k == j)
        if j and sheet[j - 1].next is entry: sheet[j - 1].next = entry.next
        entry.left = True
        sheet.remove(entry)
    return act

def judge(called, n, i, j, order):
    """What went wrong: somebody skipped, somebody twice, somebody called after it had left."""
    after = called[called.index(i) + 1:]
    return (any(k not in called for k in range(n) if k != j), len(set(called)) < len(called), j in after)

def table(n):
    return {name: {(i, j): judge(play(loop, n, i, leaves(j)), n, i, j, None) for i in range(n) for j in range(n)} for name, loop in LOOPS.items()}

if __name__ == "__main__":
    if sys.argv[1:] == ["added"]:
        for name, loop in LOOPS.items():
            def always(sheet, k=[100]):
                k[0] += 1
                e = Entry(k[0]); sheet[-1].next = e; sheet.append(e)
            print(f"{name:24}new one heard in the same round: {'yes' if len(play(loop, 3, 0, always)) > 3 else 'no'}")
    elif not sys.argv[1:]:
        print(f"{'pairs with a fault, of 55':26}{'skipped':>9}{'twice':>7}{'called after leaving':>22}")
        for name in LOOPS:
            bad = [v for n in range(1, 6) for v in table(n)[name].values()]
            assert len(bad) == 1 + 4 + 9 + 16 + 25
            print(f"{name:26}{sum(b[0] for b in bad):9}{sum(b[1] for b in bad):7}{sum(b[2] for b in bad):22}")
        assert sum(b[0] for n in range(1, 6) for b in table(n)["plain loop"].values()) == sum(n * (n - 1) // 2 for n in range(1, 6)) == 20
    else:
        sys.exit("Run: python3 rules.py     or: python3 rules.py added")
