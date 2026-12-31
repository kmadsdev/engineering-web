# pylist.py: the five fields of a real Python list, read from memory before and after a move
# Run: python3 pylist.py   (CPython from python.org, Homebrew or macOS, 64 bits)
import ctypes
import sys

if sys.implementation.name != "cpython" or hasattr(sys, "_is_gil_enabled") and not sys._is_gil_enabled():
    sys.exit("This reads the memory of the usual CPython and of no other Python.")


def fields(a_list):
    return [ctypes.c_uint64.from_address(id(a_list) + 8 * k).value for k in range(5)]


stamps = [None] * 0
last, growths, moved, copied, shown = fields(stamps), 0, 0, 0, []
for n in range(1, 1_000_001):
    stamps.append(None)
    now = fields(stamps)
    if now[4] != last[4]:                       # the capacity has changed
        growths += 1
        if now[3] != last[3] and last[4]:       # and the values lie somewhere else
            moved += 1
            copied += n - 1
        shown.append((n, last, now))
    last = now

print("Python", sys.version.split()[0])
n, before, after = next(s for s in shown if s[0] > 1_000 and s[1][3] != s[2][3])
print("\nappend %d %17s  %16s" % (n, "before", "after"))
for name, a, b in zip(("references", "type", "size", "values at", "capacity"), before, after):
    print("%-12s %16d  %16d" % (name, a, b))
print("\ncapacities:", ", ".join(str(s[2][4]) for s in shown[:12]), "...", shown[-1][2][4])
print("1,000,000 appends: %d growths, %d of them moved the values, %.1f values per append" % (growths, moved, copied / 1e6))
