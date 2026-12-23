"""How long must the random wait before the first call be? Run: python3 wait.py"""
import herd

print("wait up to   load   served after   hang-ups")
for longest in [2, 5, 7, 8, 10, 15, 30]:
    r = herd.run(lambda rng: rng.uniform(0, longest), lambda rng, n: rng.uniform(0, min(30, 0.5 * 2 ** n)))
    load = herd.N * herd.SIZE / longest / herd.SPEED
    print(f"{longest:>8} s{load:>8.0%}{r['end']:>12.0f} s{r['fails']:>11}")
