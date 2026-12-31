"""The sums of the page. Run: python3 arithmetic.py"""
day, peak = 10_000_000, 463
print(f"gifts: {day / 86400:.1f}/s on average, times 4 = {day / 86400 * 4:.0f}/s in the peak")
assert round(day / 86400 * 4) == peak
print("\ncommit after     gifts   again per crash   names or trays a day")
for s in (0.1, 1, 10, 60):
    print(f"{s:8} s {peak * s:12,.0f} {peak * s / 2:17,.0f} {86400 / s:22,.0f}")
print("\nnames kept for   names          bytes at 100 each")
for title, days in (("10 minutes at the peak", 0), ("1 day", 1), ("15 days", 15)):
    n = day * days if days else peak * 600
    print(f"{title:23} {n:12,}   {n * 100 / 1e9:6.2f} GB")
print(f"places, 2 lines: 2 rows, whatever the number of gifts")
print(f"\na crash at a random moment of a 10 s round falls between 'complete' and 'committed' (0.1 s): {0.1 / 10:.0%}")
print(f"then a transaction that has expired takes {peak * 10:,} results with it in the peak")
print(f"without waiting: 1.3 s x {peak // 2}/s of line A = {1.3 * peak / 2:.0f} gifts twice per crash in the peak")
print(f"1,000 names of the wrong day: a sender repeating 1 gift in 10,000 sends {day // 10_000:,} copies a day")
