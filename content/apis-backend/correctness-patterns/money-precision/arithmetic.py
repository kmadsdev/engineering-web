# Checks the sums of this page. Run: python3 arithmetic.py
from decimal import Decimal as D
bad = sum(repr((a / 100) + (b / 100)) != repr((a + b) / 100) for a in range(1, 1000) for b in range(a, 1000))
pairs = 999 * 1000 // 2
print(f"pairs of prices from 0.01 to 9.99 whose float sum prints wrong: {bad:,} of {pairs:,} = {bad / pairs:.1%}")
cut = sum(int(c / 100 * 100) != c for c in range(100_000))
print(f"amounts below 1,000.00 that lose a cent in int(x * 100): {cut:,} of 100,000 = {cut / 1000:.1f} %")
assert all(round(c / 100 * 100) == c for c in range(1_000_000))
half = lambda n, d: (2 * n + d) // (2 * d)
both = sum(half(g * 20, 120) + half(g * 100, 120) != g for g in range(1, 10_001))
print(f"prices up to 100.00 where tax (20 %) and net, both rounded, miss the price: {both:,} of 10,000")
assert all(half(g * 19, 119) + half(g * 100, 119) == g for g in range(1, 10_001))      # never with 19 %
total, n = 0.0, 0
while round(total * 100) == n * 12990:
    total += 129.90; n += 1
print(f"129.90 added {n:,} times: {total}, correct {D('129.90') * n}")
day = 2_000_000
print(f"a day of 129.90 orders: {day * 12990 / 100:,.0f} EUR, 32 bits full after {2**31 / (day * 12990 / 24):.2f} hours")
print(f"fee 2.9 % + 0.30: {D('129.90') * D('0.029') + D('0.30')}, booked 4.07; per day {day * D('4.07'):,.0f} against {day * (D('129.90') * D('0.029') + D('0.30')):,.0f}")
assert 384 + 500 + 116 == 1000 and [half(g * 19, 119) for g in (2495, 6500, 1500, 12990, 4500, 4990)] == [398, 1038, 239, 2074, 718, 797]
