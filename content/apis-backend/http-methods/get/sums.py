# The sums of the page, each with its check. Run: python3 sums.py
import json
instances, limit, work = 6, 10, 25
print(f"slow report: {instances * limit} s until the client gives up, {instances * work} s of database work")
running = [sum(i * limit <= t < i * limit + work for i in range(instances)) for t in range(90)]
def nginx(tries, window=None):                       # passes on until the tries or the window are used up
    t = copies = 0
    while copies < tries and (copies == 0 or window is None or t < window): copies += 1; t += limit
    return f"{copies} copies, 504 after {t} s, {copies * work} s of work"
for name, way in (("no limit", nginx(6)), ("tries 2", nginx(2)), ("tries 2, window 10 s", nginx(2, 10))): print(f"{name:<21} {way}")
print("copies of the report at the same time, at most:", max(running))
lot = lambda n: {"lot": n, "title": "Blue vase, Delft, about 1700", "price": 620, "bid": 480, "bids": 7,
                 "room": 2, "seller": 31, "photo": f"/photos/{n}.jpg", "status": "open"}
size = lambda rows: len(json.dumps({"data": rows}, separators=(",", ":")).encode())
full = size([lot(n) for n in range(101, 201)]); few = size([{k: lot(n)[k] for k in ("lot", "title", "price")} for n in range(101, 201)])
print(f"100 lots: {full:,} bytes, three fields: {few:,} bytes, {100 - 100 * few / full:.0f} % less")
print("variants of one lot with 8 free fields:", 2 ** 8)
print("lot numbers in 8,000 bytes:", (8000 - len("GET /lots?ids= HTTP/1.1") + 1) // len("212,"))
ids, orders = 32 ** 8, 2_000_000 * 3652
print(f"random ids of 8 characters: {ids:.2e}, used after 10 years: {orders:.2e}, share {100 * orders / ids:.2f} %, 1 in {ids / orders:.0f}")
print(f"receipts: {(10_583 - 10_417) / 4:.1f} a day")
assert nginx(6).startswith("6 copies, 504 after 60 s, 150") and nginx(2, 10).startswith("1 copies, 504 after 10 s, 25")
assert max(running) == 3 and round(100 * orders / ids, 2) == 0.66 and 180 * 60 // 212 == 50
