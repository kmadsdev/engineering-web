# Every load, size and cost of "Design a Chat App". Run: python3 capacity.py
DAY, B, M, K = 86400, 1e9, 1e6, 1e3
# measured by WhatsApp in 2014 (Rick Reed) and 2012 (blog)
peak_in, peak_out = 342e3 / (19 * B / DAY), 712e3 / (40 * B / DAY)
fan, life, kb = 40 / 19, 147e6 / 230e3, (35 + 14 + 18) * 2**30 / 2277845
print(f"peak factor in {peak_in:.2f} out {peak_out:.2f}, copies per message {fan:.2f}, connection life {life:.0f} s, memory {kb/K:.1f} kB")
msgs, conns, gw = 20 * B, 100 * M, 150
out = msgs * fan; pin, pout = msgs / DAY * peak_in, out / DAY * peak_out; logins = conns / life
print(f"in {msgs/DAY:,.0f}/s peak {pin:,.0f}; out {out/B:.1f} B/day {out/DAY:,.0f}/s peak {pout:,.0f}; logins {logins:,.0f}/s; register {2*logins:,.0f}/s")
print(f"per gateway: {conns/gw:,.0f} connections {conns/gw*kb/B:.1f} GB, in {pin/gw:,.0f} out {pout/gw:,.0f} logins {logins/gw:,.0f} /s; 1 M = {kb/K:.1f} GB; 128 GiB holds {128*2**30/kb/M:.1f} M")
row, seen = 198, 108                                          # bytes, from tables.sql
short, dead = out * .099 * 4 / 24, out * .001 * 30
print(f"waiting {short/B:.2f} B + dead phones {dead/B:.2f} B = {(short+dead)/B:.2f} B rows, {(short+dead)*row/B:.0f} GB, dead share {dead/(short+dead):.0%}")
print(f"keep all: {msgs*row*365/1e15:.2f} PB/year, ratio {msgs*365/(short+dead):,.0f}; seen 24 h {msgs*seen/1e12:.2f} TB, 7 d {msgs*seen*7/1e12:.1f} TB; log {pout*row/M:.0f} MB/s")
hb = 0.2 * conns / 30 + 0.8 * conns / 240
print(f"heartbeats: all 30 s {conns/30/M:.2f} M/s, all 240 s {conns/240:,.0f}/s, 20 % screen on {hb:,.0f}/s")
for i in (30, 60, 240, 540, 1800):
    wh = DAY / i * 11.576 * 1.06 / 3600
    print(f"  every {i:4} s: {DAY/i:5.0f} wakes, radio on {DAY/i*11.576/3600:5.2f} h, {wh:5.2f} Wh = {wh/15.4:.1%} of 15.4 Wh, worst detection {i+10} s")
for n in (2, 1024, 100_000):
    print(f"  group {n:7,}: copies {(n-1)*row/K:10,.1f} kB, body once + 48 B refs {(198+(n-1)*48)/K:9,.1f} kB, 70 us per send = {(n-1)*70e-6:.3f} s, messages/s = whole service {pout/(n-1):,.1f}")
dev = 1024 * 5 - 1
print(f"sender keys: {dev:,} devices x 75 B = {dev*75/K:.0f} kB; receipts 1000 x 1023 x 2 = {1000*1023*2:,}; pointers {1024*16/K:.1f} kB")
up = msgs * .05 * 200e3
print(f"media: up {up/1e12:.0f} TB/day, down {up*fan/1e12:.0f} TB/day = {up*fan*8/DAY/B:.0f} Gbit/s, 30 days {up*30/1e15:.1f} PB")
text, pong = out * 205, hb * 80 * DAY
print(f"text out {text/1e12:.1f} TB/day, pongs {pong/1e12:.1f} TB/day; last-seen to 200 contacts {logins*200/M:.0f} M/s")
srv = 228 * .8568 * 730; tr = (up * fan + text + pong) * 30.4 / B * .02; blob = up * 30 / B * .02
print(f"cost/month: servers {srv:,.0f}, traffic {tr:,.0f}, blobs {blob:,.0f}, total {srv+tr+blob:,.0f} = {(srv+tr+blob)/500e6*100:.3f} cents per user")
