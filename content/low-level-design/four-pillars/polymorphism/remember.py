# What Python writes into its own instruction after it has seen a kind, and what it costs when the next one is another kind.
# .research/lab python3 remember.py. Needs Python 3.11 or later.
import dis, sys, time
if sys.version_info < (3, 11): sys.exit("this needs Python 3.11 or later")
SOURCE = "def total(pens):\n    s = 0\n    for pen in pens: s += pen.area()\n    return s\n"
def fresh():                                                       # a copy of the loop that has seen nothing yet
    space = {}; exec(SOURCE, space); return space["total"]
def new_kind(name): return type(name, (), {"area": eval("lambda self: 1.0")})   # all kinds do the same work
kinds = [new_kind(n) for n in ("Circle", "Rect", "Triangle")]
N = 3000
rows = {"one kind": [kinds[0]() for _ in range(N)], "three, by kind": [kinds[i * 3 // N]() for i in range(N)], "three, in turns": [kinds[i % 3]() for i in range(N)]}
loops, best = {name: fresh() for name in rows}, dict.fromkeys(rows, 1e9)
name_now = lambda f: next(i.opname for i in dis.get_instructions(f, adaptive=True) if "ATTR" in i.opname)
print("before the first call:", name_now(fresh()))
for _ in range(400):
    for name, row in rows.items():
        start = time.perf_counter_ns(); loops[name](row)
        best[name] = min(best[name], (time.perf_counter_ns() - start) / N)
print("after circles only:   ", name_now(loops["one kind"]))
for name, t in best.items(): print(f"{name:16} {t:5.1f} ns per pen")
