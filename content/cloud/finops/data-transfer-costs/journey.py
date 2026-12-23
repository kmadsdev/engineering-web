# One seat map from the bucket to a phone in Lisbon: clock and meters. Run: python3 journey.py
# Set: 45 ms one way to Lisbon, 0.25 ms per call in a zone and 0.75 ms between zones (there and back),
# 30 ms until the bucket's first byte, 5 Gbit/s inside the region, 20 ms to draw, 50 Mbit/s to the phone.
SIZE = 1_400_000
packets = -(-SIZE // 1448)
wire = SIZE + packets * 52                      # bytes with IPv4 and TCP headers
gb = wire / 1e9
inside, phone = wire * 8 / 5e9 * 1000, wire * 8 / 50e6 * 1000      # ms
print(f"{packets} packets x 52 bytes of headers + {SIZE:,} = {wire:,} bytes, {(wire / SIZE - 1) * 100:.1f} % more")
print(f"{inside:.2f} ms on a link inside the region, {phone:.2f} ms on the phone's\n")
t = total = 0
def step(ms, who, price=0):
    global t, total
    t += ms; total += price * gb * 1e6
    print(f"{t:8.2f} ms  {who:<44}{'+' + format(price * gb * 1e6, '.2f') if price else '':>7}{total:9.2f}")
print("The long way                                             $ per million views")
step(0, "phone asks for the map")
step(45, "request reaches the seat service in zone b")
step(.375, "request reaches the renderer in zone a")
step(30, "the bucket starts to send")
step(inside, "through the NAT gateway to the renderer", .045)
step(20, "the renderer has drawn the map")
step(.375 + inside, "out of zone a", .01)
step(0, "into zone b, at the seat service", .01)
step(0, "the first bytes leave the region", .05)
step(45 + phone, "the phone has the whole map")
assert abs(total - gb * 1e6 * .115) < 1e-9
t = total = 0
print("\nWith a CDN that has the map (Lisbon, 5 ms away)")
step(0, "phone asks for the map")
step(5, "request reaches the edge, the map leaves", .03)
total += 1.20                                    # $0.012 per 10,000 requests in Europe
print(f"{'one request':>24}{'+1.20':>40}{total:9.2f}")
step(5 + phone, "the phone has the whole map")
print("\nbytes of a message   on the wire with TLS   more")
for n in 100, 1_000, 16_000, 1_400_000:
    records = -(-n // 16_384); body = n + 22 * records
    w = body + -(-body // 1448) * 52
    print(f"{n:>18,}{w:>23,}{(w / n - 1) * 100:>6.1f} %")
print(f"jumbo frames of 9,001 bytes: headers are {52 / (9001 - 52) * 100:.2f} % of the content instead of {52 / 1448 * 100:.2f} %")
