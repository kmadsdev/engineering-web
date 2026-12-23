"""One month of the same ticket shop in three sizes, list prices of us-east-1, December 2026.
Run: python3 sizes.py           python3 sizes.py scene"""
import sys
HOURS = 730
#            requests   VMs (count, $/h)   database $/h, GB   NAT GB   bucket GB
SHOPS = {"one theater": (100_000, 2, 0.0208, 0.065, 20, 1, 10),
         "a city": (30_000_000, 4, 0.096, 0.356, 200, 100, 200),
         "a country": (3_000_000_000, 40, 0.192, 4.0, 4000, 10_000, 20_000)}

def internet(gb):
    cost, left = 0, max(0, gb - 100)                       # the first 100 GB of a month are free
    for size, price in ((10_240, .09), (40_960, .085), (102_400, .07), (float("inf"), .05)):
        cost += min(left, size) * price
        left -= min(left, size)
    return cost

def bill(requests, n, vm, db, db_gb, nat_gb, s3_gb):
    out_gb = requests * 50 / 1e6                            # 50 KB per answer
    return {"internet": internet(out_gb),
            "machines": n * (vm * HOURS + 20 * 0.08),       # each with a disk of 20 GB
            "database": db * HOURS + db_gb * 0.23,
            "load balancer": 0.0225 * HOURS + out_gb * 0.008,   # one capacity unit per GB and hour
            "NAT gateways": 2 * 0.045 * HOURS + nat_gb * 0.045,
            "addresses": 4 * 0.005 * HOURS,
            "bucket": s3_gb * 0.023}
BILLS = {name: bill(*v) for name, v in SHOPS.items()}

if __name__ == "__main__" and sys.argv[1:] == ["scene"]:
    evening = {"60 chairs": 60 * .02 * 5, "6 lamps": 6 * .50 * 5, "piano": 6 * 5, "curtain": .8 * 5, "van": 3 * 5}
    late = 6 * .50 * 48
    for k, v in evening.items(): print(f"{k:12} {v:7.2f}")
    print(f"evening      {sum(evening.values()):7.2f}\nlamps, 48 h  {late:7.2f}\nbill         {sum(evening.values()) + late:7.2f}")
    assert sum(evening.values()) == 70 and late == 144
elif __name__ == "__main__":
    print(f"{'$ per month':15}" + "".join(f"{n:>14}" for n in BILLS))
    for line in BILLS["a city"]: print(f"{line:15}" + "".join(f"{b[line]:>14,.2f}" for b in BILLS.values()))
    print(f"{'together':15}" + "".join(f"{sum(b.values()):>14,.2f}" for b in BILLS.values()))
    print(f"{'largest line':15}" + "".join(f"{max(b, key=b.get):>14}" for b in BILLS.values()))
    print(f"{'its share':15}" + "".join(f"{max(b.values()) / sum(b.values()):>14.0%}" for b in BILLS.values()))
    print(f"{'$ per million':15}" + "".join(f"{sum(b.values()) / SHOPS[n][0] * 1e6:>14,.2f}" for n, b in BILLS.items()))
