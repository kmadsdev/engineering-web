# Step 2: the same for a company. The gate gets cheaper with volume, tier by tier.
INF = float("inf")
GATE = [(10_240, .09), (51_200, .085), (153_600, .07), (INF, .05)]     # up to so many GB, $ per GB
CDN = [(10_240, .085), (51_200, .08), (153_600, .06), (512_000, .04), (1_048_576, .03), (INF, .025)]
FLAT = {"zones": .02, "nat": .045, "hub": .02, "endpoint": .01, "free": 0}

marola = {"internet": ("gate", 900_000), "Kafka": ("zones", 900_000), "service calls": ("zones", 800_000),
          "database replicas": ("zones", 500_000), "network balancer": ("zones", 300_000),
          "NAT to the bucket": ("nat", 300_000), "NAT to the queue": ("nat", 60_000),
          "NAT to the internet": ("nat", 90_000), "hub between networks": ("hub", 60_000)}
HOURS = 3 * .045 * 730 + 80 * .05 * 730                                # 3 NAT gateways, 80 hub connections

def tiers(gb, table):
    cost = low = 0
    for high, price in table:
        cost += max(0, min(gb, high) - low) * price
        low = high
    return cost

def cost(kind, gb):
    if kind == "gate": return tiers(gb, GATE)
    if kind == "cdn": return tiers(gb, CDN)
    return gb * FLAT[kind]

def total(arrows):
    return sum(cost(*arrow) for arrow in arrows.values()) + HOURS

if __name__ == "__main__":
    for name, arrow in sorted(marola.items(), key=lambda a: -cost(*a[1])):
        print(f"{name:<22}{arrow[1] / 1000:>5.0f} TB  ${cost(*arrow):>7,.0f}")
    print(f"{'hours of the gateways':<30}  ${HOURS:>7,.0f}\n{'a month':<30}  ${total(marola):>7,.0f}")
    assert round(tiers(900_000, GATE), 2) == 921.60 + 3481.60 + 7168 + 37320    # by hand
