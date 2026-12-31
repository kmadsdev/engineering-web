# The slow motion: Anna and Anne through FNV-1a and the finalizer, step by step. Run: python3 steps.py
MASK, PRIME = 2**64 - 1, 0x100000001b3
ns = lambda cycles: cycles / 3.7                      # REF-M: 3.7 cycles per nanosecond
rows, cycle = [], 0
def show(what, cost):
    global cycle
    cycle += cost
    d = a ^ e
    rows.append((ns(cycle), what, a, e, bin(d).count("1")))
a = e = 0xcbf29ce484222325
show("start value", 0)
for x, y in zip(b"Anna", b"Anne"):
    a, e = a ^ x, e ^ y; show(f"xor {x:02x}" + (f" / {y:02x}" if x != y else ""), 1)
    a, e = a * PRIME & MASK, e * PRIME & MASK; show("times prime", 3)
fold = lambda h: h ^ h >> 33
for c in (0xff51afd7ed558ccd, 0xc4ceb9fe1a85ec53):
    a, e = fold(a), fold(e); show("xor shift 33", 2)
    a, e = a * c & MASK, e * c & MASK; show("times " + f"{c:x}"[:4] + "...", 3)
a, e = fold(a), fold(e); show("xor shift 33", 2)
assert (a, e) == (0xfbc53d1fed00e61c, 0x64b1f361a7e0032c)
if __name__ == "__main__":
    for t, what, x, y, n in rows:
        print(f"{t:4.1f} ns  {what:14}  {x:016x}  {y:016x}  {n:2} {'bit differs' if n == 1 else 'bits differ'}")
