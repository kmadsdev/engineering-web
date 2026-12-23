# Prices a diagram given as a list of arrows. Run: python3 paths.py
# List prices of us-east-1, publication date 2026-12-16 (CDN 2026-12-18). 1 TB = 1,000 GB of the list.
from math import cos, pi
INF = float("inf")
OUT = [(10240, .09), (51200, .085), (153600, .07), (INF, .05)]
CDN = [(10240, .085), (51200, .08), (153600, .06), (512000, .04), (1048576, .03), (INF, .025)]
AZURE = [(100, 0), (10335, .087), (51295, .083), (153695, .07), (INF, .05)]
GOOGLE = [(1, 0), (1024, .12), (10240, .11), (INF, .08)]          # premium, to North America, per GiB
FLAT = {"same zone": 0, "zone": .02, "nat": .045, "hub": .02, "endpoint": .01, "s3": 0}

def tiers(gb, table):
    cost = low = 0
    for high, price in table:
        cost += max(0, min(gb, high) - low) * price
        low = high
    return cost

def price(arrows):
    total = sum(gb * FLAT[kind] for _, kind, gb in arrows if kind in FLAT)
    total += tiers(sum(gb for _, k, gb in arrows if k == "internet"), OUT)
    return total + tiers(sum(gb for _, k, gb in arrows if k == "cdn"), CDN)

marola = [("shop to phones", "internet", 900_000), ("Kafka", "zone", 900_000),
          ("service calls", "zone", 800_000), ("database replicas", "zone", 500_000),
          ("network balancer", "zone", 300_000), ("private subnets out", "nat", 450_000),
          ("VPC to VPC", "hub", 60_000)]
for name, kind, gb in marola:
    print(f"{name:<20}{kind:<10}{gb/1000:6.0f} TB  ${price([(name, kind, gb)]):>9,.0f}")
fixed = 3 * .045 * 730 + 80 * .05 * 730
print(f"{'gateway hours':<40} ${fixed:>8,.0f}\n{'total':<40} ${price(marola) + fixed:>8,.0f}\n")

print("900,000 GB out, by list")
for name, t in ("AWS", OUT), ("CDN", CDN), ("Azure", AZURE), ("Google", GOOGLE):
    print(f"  {name:<8}${tiers(900_000, t):>9,.0f}")
print(f"  AWS if 1 GB = 2^30 bytes: {900e12/2**30:,.0f} GB, ${tiers(900e12/2**30, OUT):,.0f}")
save = (tiers(900_000, OUT) - tiers(900_000, CDN)) / 900_000
print(f"  CDN saves ${save:.5f} per GB, one request costs $0.000001: equal at {1e-6/save*1e6:.0f} kB per object\n")

packets = -(-1_400_000 // 1448)
wire = (1_400_000 + packets * 52) / 1e6
print(f"seat map: {packets} packets x 52 B of headers, {wire:.4f} MB on the wire (+{(wire/1.4-1)*100:.1f} %)")
for name, p in ("NAT", .045), ("between zones", .02), ("internet, last tier", .05), ("CDN, tier at .03", .03):
    print(f"  {name:<20} ${wire*1000*p:7.2f} per million views")

day = sorted(6000 + 14000 * ((1 - cos(2*pi*(m/60-3)/24)) / 2)**1.466 for m in range(0, 1440, 5))
mean = 900e12 * 8 / (730 * 3600) / 1e6
p95 = mean * day[int(.95*len(day))-1] / (sum(day)/len(day))
print(f"\n900 TB = {mean:,.0f} Mbit/s on average, {p95:,.0f} at the 95th percentile, x $0.08 = ${p95*.08:,.0f} a month")
for u in 1, .4, .2:
    c = .08 / (328.5 * u)
    print(f"  used {u*100:3.0f} %: {c*100:.4f} cents per GB, list .05 is {.05/c:3.0f} times, .09 is {.09/c:3.0f} times")
