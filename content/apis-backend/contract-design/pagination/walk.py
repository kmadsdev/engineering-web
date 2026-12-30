"""What a walk through a whole list costs, by hand. Run: python3 walk.py"""


def offset_rows(pages, size):
    """page p skips (p - 1) x size rows and returns size"""
    return size * pages * (pages + 1) // 2


assert offset_rows(100, 10) == sum(p * 10 for p in range(1, 101)) == 50_500
print("Ida's wall:   100 pictures of 10   ", f"{offset_rows(100, 10):>17,} cards touched, {offset_rows(100, 10) - 1000:,} of them only counted")
print("Big shop: 400,000 pages of 100     ", f"{offset_rows(400_000, 100):>17,} rows touched with OFFSET")
print("Big shop: 400,000 pages, 101 read  ", f"{400_000 * 101:>17,} rows touched with a cursor")
print(f"At 65 ns per row that's {offset_rows(400_000, 100) * 65e-9 / 86400:.1f} days of one core, all in memory")
requests, limit, page, rtt = 400_000, 100, 26_210, 0.080
print(f"Volume: {requests * page / 1e9:.2f} GB in {requests:,} answers")
print(f"One after the other at {rtt * 1000:.0f} ms: {requests * rtt / 3600:.1f} h. At the limit of {limit}/s: {requests / limit / 60:.0f} min")
