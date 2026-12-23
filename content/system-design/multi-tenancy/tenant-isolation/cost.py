# What a tenant costs a month in each design. Run: python3 cost.py table | curve
# Prices: Azure Retail Prices API, Azure Database for PostgreSQL flexible server, East US, read on December 23, 2026
import math, sys
HOURS = 730
SMALL = 0.017 * HOURS          # B1ms: 1 vCPU, 2 GiB
LARGE = 4 * 0.125 * HOURS      # 4 vCores of the Edsv5 series, 32 GiB
DISK, LEAST = 0.115, 32        # dollars per GB and month, smallest disk in GiB
GB = 1.4e9 * 2000 / 1e9 / 8000 # an average tenant: 175,000 invoices of 2 KB = 0.35 GB
PER_SERVER = {"bridge": 160, "pool": 8000 / 24}

def month(design, n):
    if design == "silo": return n * (SMALL + LEAST * DISK)
    servers = math.ceil(n / PER_SERVER[design])
    return servers * LARGE + max(n * GB, servers * LEAST) * DISK

SIZES = 10, 100, 1000, 8000, 10000
assert round(month("silo", 1), 2) == 16.09 and math.ceil(8000 / PER_SERVER["pool"]) == 24
if __name__ == "__main__" and sys.argv[1] == "table":
    print("tenants" + "".join(f"{d:>10}" for d in ("silo", "bridge", "pool")) + "   dollars per tenant and month")
    for n in SIZES: print(f"{n:7,}" + "".join(f"{month(d, n) / n:10.2f}" for d in ("silo", "bridge", "pool")))
    print("all 8,000: " + ", ".join(f"{d} ${month(d, 8000):,.0f}" for d in ("silo", "bridge", "pool")))
    print("the pool's server is paid off from tenant", next(n for n in range(1, 999) if month("pool", n) < month("silo", n)))
elif __name__ == "__main__":
    for e in range(0, 61):
        n = round(10 * 1000 ** (e / 60)); print(n, *(round(month(d, n) / n, 3) for d in ("silo", "bridge", "pool")))
