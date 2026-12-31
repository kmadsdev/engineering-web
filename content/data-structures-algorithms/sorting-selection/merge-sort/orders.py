"""Time of the page's sort and of Python's own on five orders of input. Run: python3 orders.py"""
import random, sys, time
import count
from count import step2, step4

N, ROUNDS = 50_000, 3
lists = {name: [(day, place) for place, day in enumerate(days)] for name, days in count.orders(N, random.Random(35)).items()}
ways = {"step2": step2.sort, "step4": step4.sort, "sorted": lambda photos: sorted(photos, key=lambda photo: photo[0])}
best = {}
for _ in range(ROUNDS):
    for name, photos in lists.items():
        for way, sort in ways.items():
            for _ in range(5 if way == "sorted" else 1):
                start = time.perf_counter()
                after = sort(photos)
                took = 1000 * (time.perf_counter() - start)
                best[name, way] = min(took, best.get((name, way), 1e9))
            assert after == sorted(photos)
print(f"ms for {N:,} photos, Python {sys.version_info[0]}.{sys.version_info[1]}    step2   step4   sorted")
for name in lists:
    print(f"{name:36} {best[name, 'step2']:7.0f} {best[name, 'step4']:7.0f} {best[name, 'sorted']:8.2f}")
