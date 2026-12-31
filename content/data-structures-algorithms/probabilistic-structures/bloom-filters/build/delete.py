# Break it: delete a key by clearing its bits. Then the cure with counters.
from step2 import Bloom

f = Bloom(1_000, 0.01)
counters = bytearray(f.bits)                 # a real one packs each counter into 4 bits
for i in range(1_000):
    f.add(f"record {i}")
    for p in f.places(f"record {i}"):
        counters[p] += 1
print("highest counter:", max(counters))

for i in range(100):                         # the first 100 are sold
    for p in f.places(f"record {i}"):
        f.data[p >> 3] &= ~(1 << (p & 7)) & 255
        counters[p] -= 1
rest = [f"record {i}" for i in range(100, 1_000)]
print("bits cleared:  ", sum(k not in f for k in rest), "of the 900 records left are denied")
print("counted down:  ", sum(any(counters[p] == 0 for p in f.places(k)) for k in rest), "of 900 are denied")

wrong = next(f"stranger {i}" for i in range(10_000) if all(counters[p] for p in f.places(f"stranger {i}")))
for p in f.places(wrong):                    # delete something that was never added
    counters[p] -= 1
print(f"{wrong!r} deleted, never added:",
      sum(any(counters[p] == 0 for p in f.places(k)) for k in rest), "of 900 are denied")
