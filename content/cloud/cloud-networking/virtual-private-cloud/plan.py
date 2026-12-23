"""Do the pods fit on the day a zone is gone? Run: python3 plan.py"""
PER_ZONE = 2 ** (32 - 19) - 5                            # a /19 minus the five addresses AWS keeps
PODS = 22_000
print(f"room for applications per zone: {PER_ZONE:,}")
print(f"{'pods':>7}{'3 zones':>9}{'2 zones':>9}")
for pods in (12_000, 16_374, PODS, 24_561):
    three, two = -(-pods // 3), -(-pods // 2)
    print(f"{pods:7,}{three:9,}{two:9,}  {'fits always' if two <= PER_ZONE else 'only while all zones live' if three <= PER_ZONE else 'too many'}")
assert PER_ZONE * 2 == 16_374 and PER_ZONE * 3 == 24_561 and PODS // 2 - PER_ZONE == 2_813
free = 2 ** (32 - 18) - 5
print(f"with a second range, one /18 per zone: {free:,}, enough for {2 * free:,} pods with a zone gone")
neon = 3 * (2 ** (32 - 20) - 5)
print(f"three /20 as at Neon: {neon:,}")
