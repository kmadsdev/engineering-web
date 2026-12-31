# When which byte is added, on the way from the laptop to the server. Set times, computed sums.
# Run: python3 walk.py
STACK, ROUTER, ONE_WAY = 10.0, 5.0, 100_000.0      # microseconds, all set
TO_LAST_BIT = (8 + 14 + 20 + 32 + 44 + 4) * 8 / 1000   # preamble and frame, 122 bytes at 1 Gbit/s
FIRST_CABLE = 0.05                                  # 10 m at 200 m per microsecond
assert abs(TO_LAST_BIT - 0.976) < 1e-9          # the gap of 12 comes after the last bit

rows = [(0, "laptop", "program calls write", 44),
        (4, "laptop", "TCP adds 32", 76),
        (7, "laptop", "IP adds 20", 96),
        (9, "laptop", "Ethernet adds 14", 110),
        (STACK, "card", "card adds CRC 4, preamble 8, gap 12", 134)]
at_router = STACK + TO_LAST_BIT + FIRST_CABLE
rows += [(at_router, "router 1", "CRC checked, 18 bytes removed", 96),
         (at_router + ROUTER, "router 1", "TTL 63, new MACs, new CRC, sent", 134),
         (ONE_WAY, "server", "card checks the CRC, TTL is 50", 110),
         (ONE_WAY + 3, "server", "Ethernet and IP removed", 76),
         (ONE_WAY + STACK, "server", "TCP removed, read returns", 44)]
for time, place, what, size in rows:
    print(f"{time:12,.2f} us  {place:9} {what:37} {size:4} bytes")
