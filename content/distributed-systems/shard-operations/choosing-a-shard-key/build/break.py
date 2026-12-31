# Break it: the same shards, but buyers ask more and more. Run: python3 break.py
from step1 import KEYS, QUESTIONS, total


def with_buyers(rate):
    return {**QUESTIONS, "my orders, for a buyer": (rate, {"buyer_id"})}


print("my orders/s " + "".join(f"{k:>12}" for k in KEYS) + "   best key")
for rate in (2500, 10000, 15000, 16000, 30000):
    sums = {k: total(k, with_buyers(rate)) for k in KEYS}
    print(f"{rate:11,} " + "".join(f"{sums[k]:12,}" for k in KEYS) + f"   {min(sums, key=sums.get)}")
tie = (total("buyer_id", with_buyers(0)) - total("shop_id", with_buyers(0))) / 15
assert abs(total("buyer_id", with_buyers(tie)) - total("shop_id", with_buyers(tie))) < 1e-6
print(f"shop_id and buyer_id are equal at {tie:,.0f} a second")
