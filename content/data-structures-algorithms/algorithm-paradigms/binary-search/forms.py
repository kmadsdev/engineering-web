# Three right forms of the loop and three mixtures, on every strip of length 0 to 8.
def run(start, go, middle, on_yes, on_no, answer, strip):
    lo, hi = start(len(strip))
    for _ in range(50):
        if not go(lo, hi): return answer(lo, hi)
        mid = middle(lo, hi)
        if strip[mid]: hi = on_yes(mid)
        else: lo = on_no(mid)
    return "endless"

down, up = (lambda l, h: (l + h) // 2), (lambda l, h: (l + h + 1) // 2)
same, less, more = (lambda m: m), (lambda m: m - 1), (lambda m: m + 1)
FORMS = {
    "two fingers":                       (lambda n: (-1, n),    lambda l, h: h - l > 1, down, same, same, lambda l, h: h),
    "half-open":                         (lambda n: (0, n),     lambda l, h: l < h,     down, same, more, lambda l, h: l),
    "closed":                            (lambda n: (0, n - 1), lambda l, h: l <= h,    down, less, more, lambda l, h: l),
    "last no, rounded up":               (lambda n: (-1, n - 1), lambda l, h: l < h,    up,   less, same, lambda l, h: l + 1),
    "last no, rounded down":             (lambda n: (-1, n - 1), lambda l, h: l < h,    down, less, same, lambda l, h: l + 1),
    "closed start, half-open steps":     (lambda n: (0, n - 1), lambda l, h: l < h,     down, same, more, lambda l, h: l),
    "half-open start, closed yes":       (lambda n: (0, n),     lambda l, h: l < h,     down, less, more, lambda l, h: l),
}
strips = [[i >= first for i in range(n)] for n in range(9) for first in range(n + 1)]
print(f"{len(strips)} strips                      right  wrong  endless")
for name, form in FORMS.items():
    got = [run(*form, s) for s in strips]
    want = [s.index(True) if True in s else len(s) for s in strips]
    right, endless = sum(g == w for g, w in zip(got, want)), got.count("endless")
    print(f"{name:32} {right:5}  {len(strips) - right - endless:5}  {endless:7}")
