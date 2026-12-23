# What the average and the p99 say when a few payments take 3 s. 200,000 simulated orders per row. Run: python3 tail.py
import math, random, sys
sys.path.insert(0, "build")
from step2 import STATIONS, order_ms, percentile
rnd = random.Random(3)
fast = [order_ms(rnd) for _ in range(200_000)]
print(f"sum of the medians {sum(m for m, _ in STATIONS.values())} ms, sum of the p99 {sum(p for _, p in STATIONS.values())} ms")
print(f"p50 {percentile(fast, 50):.0f} ms, p99 {percentile(fast, 99):.0f} ms of the sum")
print("slow %  average   p50    p99  p99.9")
for pct in (0, 0.2, 0.4, 0.8, 0.9, 1.0, 1.1, 1.5, 2, 3):
    k = round(len(fast) * pct / 100)
    ms = [v + 2840 if i < k else v for i, v in enumerate(fast)]
    print(f"{pct:5.1f} {sum(ms) / len(ms):8.0f} {percentile(ms, 50):5.0f} {percentile(ms, 99):6.0f} {percentile(ms, 99.9):6.0f}")
odd = [order_ms(rnd) + sum(2840 for _ in STATIONS if rnd.random() < 0.008) for _ in fast]
one = [percentile([m * math.exp(rnd.gauss(0, 1) * k) + 2840 * (rnd.random() < 0.008) for _ in fast], 99)
       for m, k in ((m, math.log(p / m) / 2.326) for m, p in STATIONS.values())]
print(f"if each station is 3 s slow in 0.8 % of its calls: sum of the p99 {sum(one):.0f} ms, p99 of the sum {percentile(odd, 99):.0f} ms")
