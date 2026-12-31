# The bytes behind a Python list, and what a million numbers weigh. Standard CPython build only.
import array, ctypes, struct, sys, tracemalloc

if sys.implementation.name != "cpython" or getattr(sys, "_is_gil_enabled", lambda: True)() is False:
    sys.exit("needs the standard build of CPython")

choir = []
for seat in range(17):
    choir.append(100 + seat)

head = ctypes.string_at(id(choir), 40)                       # the object that the name "choir" points to
count, kind, length, seats, capacity = struct.unpack("<5q", head)
assert kind == id(list)
print("offset 16  length    ", head[16:24].hex(" "), " =", length)
print("offset 24  pointer   ", "(another address in each run)")
print("offset 32  capacity  ", head[32:40].hex(" "), " =", capacity)

row = struct.unpack("<17q", ctypes.string_at(seats, 17 * 8))  # what lies in the seats: addresses
assert row[12] == id(choir[12]) and row[16] == id(choir[16])
first = row[0]
print("in the seats: the address of 100, then", " ".join(f"+{(p - first)}" for p in row[1:5]), "...")
number = ctypes.string_at(row[12], 28)
print("seat 12 leads to an object of", sys.getsizeof(choir[12]), "bytes, the last four:", number[24:28].hex(" "), "=", number[24])

def weight(make):
    tracemalloc.start()
    kept = make()
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    return size / 1e6, len(kept)

start = 10**6                                                # numbers that Python doesn't keep ready
print(f"list of 1,000,000 numbers:   {weight(lambda: [start + i for i in range(10**6)])[0]:5.1f} MB")
print(f"array of 1,000,000 numbers:  {weight(lambda: array.array('q', range(start, 2 * start)))[0]:5.1f} MB")
