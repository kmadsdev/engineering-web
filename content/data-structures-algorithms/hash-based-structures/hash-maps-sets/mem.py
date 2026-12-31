# Bytes per entry of a dict with 1,000,000 entries, computed from the C structs and measured. python3 mem.py
import sys, tracemalloc

def computed(n, entry):
    slots = 8
    while slots * 2 // 3 < n: slots *= 2
    index = 1 if slots <= 0xff else 2 if slots <= 0xffff else 4
    return (slots * index + slots * 2 // 3 * entry) / n, slots

n = 1_000_000
for name, entry, make in (("int keys", 24, lambda i: i * 1009 + 2000), ("str keys", 16, lambda i: "s%07d" % i)):
    tracemalloc.start()
    d = {}
    for i in range(n): d[make(i)] = i + 100000
    total = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    c, slots = computed(n, entry)
    print(f"{name}: 2^{slots.bit_length() - 1} index slots, table computed {c:.2f}, getsizeof {sys.getsizeof(d) / n:.2f}, "
          f"with key and value objects {total / n:.1f} bytes per entry")
print("sizes:", sys.getsizeof(10**6), "int,", sys.getsizeof("s0000001"), "str of 8")
s = set(range(1000, 1000 + n))
print(f"set of ints: {sys.getsizeof(s) / n:.2f} bytes per entry without the objects")
