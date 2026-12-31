# The sums that the page does by hand. Run: python3 sums.py
million = 1_000_000
for name, size in (("client or server", 3200), ("router 1, conntrack entry", 256), ("routers 2 to 13", 0), ("router 14, balancer", 320)):
    print(f"{name:27}{size:6,} bytes a connection, {size * million / 1e9:5.3f} GB for a million")
none_lost = .999 ** 300
print(f"no packet of 300 lost at 0.1 %: {none_lost:.0%}, lost on average: {300 * .001:.1f}")
print(f"novel: {300 * 1448:,} bytes")
applications, links = 5, 6
print(f"pieces of code: {applications} x {links} = {applications * links} without IP, {applications} + {links} = {applications + links} with it")
hours = 24 * 60 - (22 * 60 + 55) + 24 * 60 + 11 * 60        # Friday 22:55 to Sunday 11:00
print(f"load balancer in service: {hours // 60} h {hours % 60} min")
print(f"names with 3 digits: {10 ** 3 - 1}, with 3 letters: {26 ** 3 - 1:,}")
rate, hop = 1e9 / 8, .2 / 15
print(f"one of 15 links, there and back: {hop * 1000:.1f} ms, on the way at 1 Gbit/s: {rate * hop / 1e6:.2f} MB")
assert (hours, 300 * 1448) == (36 * 60 + 5, 434400) and round(none_lost, 2) == .74
