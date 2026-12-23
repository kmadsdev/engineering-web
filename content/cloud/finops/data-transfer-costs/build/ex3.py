# Exercise 3: from which file size on does the CDN pay, per request and per gigabyte?
from step2 import CDN, GATE, tiers
gb = 900_000
per_gb = (tiers(gb, GATE) - tiers(gb, CDN)) / gb
print(f"the CDN saves ${per_gb:.5f} per GB and costs $0.000001 per request")
for kb in 20, 71, 200, 1_400:
    requests = gb * 1e6 / kb
    print(f"{kb:>6,} kB per file: {requests / 1e9:>5.1f} billion requests, saves ${per_gb * gb - requests * 1e-6:>8,.0f} a month")
