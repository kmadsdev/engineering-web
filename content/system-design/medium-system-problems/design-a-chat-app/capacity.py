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
row, seen, ptr = 254, 125, 147                                     # bytes, tables.sql, indexes grown row by row
short, dead = out * .099 * 4 / 24, out * .001 * 30
print(f"waiting {short/B:.2f} B + dead phones {dead/B:.2f} B = {(short+dead)/B:.2f} B rows, {(short+dead)*row/B:.0f} GB, dead share {dead/(short+dead):.0%}")
print(f"keep all: {msgs*row*365/1e15:.2f} PB/year, ratio {msgs*365/(short+dead):,.0f}; seen 24 h {msgs*seen/1e12:.2f} TB, 7 d {msgs*seen*7/1e12:.1f} TB; log {pout*row/M:.0f} MB/s")
hb = 0.2 * conns / 30 + 0.8 * conns / 240
print(f"heartbeats: all 30 s {conns/30/M:.2f} M/s, all 240 s {conns/240:,.0f}/s, 20 % screen on {hb:,.0f}/s")
for i in (30, 60, 240, 540, 1800):
    wh = DAY / i * 11.576 * 1.06 / 3600
    print(f"  every {i:4} s: {DAY/i:5.0f} wakes, radio on {DAY/i*11.576/3600:5.2f} h, {wh:5.2f} Wh = {wh/15.4:.1%} of 15.4 Wh, worst detection {i+10} s")
for n in (2, 1024, 100_000):
    print(f"  group {n:7,}: copies {(n-1)*row/K:10,.1f} kB, body once + pointers {(row+(n-1)*ptr)/K:9,.1f} kB; body of 2 kB: {(row+1935)*(n-1)/K:10,.0f} and {(row+1935+(n-1)*ptr)/K:8,.0f} kB, 70 us per send = {(n-1)*70e-6:.3f} s, messages/s = whole service {pout/(n-1):,.1f}")
dev = 1024 * 5 - 1
print(f"sender keys: {dev:,} devices x 129 B = {dev*129/K:.0f} kB; receipts 1000 x 1023 x 2 = {1000*1023*2:,}")
up = msgs * .05 * 200e3
print(f"media: up {up/1e12:.0f} TB/day, down {up*fan/1e12:.0f} TB/day = {up*fan*8/DAY/B:.0f} Gbit/s, 30 days {up*30/1e15:.1f} PB")
text, pong = out * 205, hb * 80 * DAY
print(f"text out {text/1e12:.1f} TB/day, pongs {pong/1e12:.1f} TB/day; last-seen to 200 contacts {logins*200/M:.0f} M/s")
srv = (150 + 48 + 48 + 30) * .8568 * 730;                     # gateways, mailboxes, conversations, register and routing
tr = (up * fan + text + pong) * 30.4 / B * .02; blob = up * 30 / B * .02
print(f"cost/month: servers {srv:,.0f}, traffic {tr:,.0f}, blobs {blob:,.0f}, total {srv+tr+blob:,.0f} = {(srv+tr+blob)/500e6*100:.3f} cents per user")
print(f"media share of the bill {(up*fan*30.4/B*.02 + blob)/(srv+tr+blob):.0%}, others than gateways {126*.8568*730:,.0f}")
both = out * row + msgs * (seen + row)                        # mailboxes, and seen + post of the conversations
print(f"copy to a second region: {both/DAY/M:.0f} MB/s on average = {both*30.4/B*.02:,.0f} a month")
print(f"conversation servers: {pin*3/48:,.0f} commits/s and {msgs*seen*3/48/B:.0f} GB of seen each; mailbox servers: {pout*3/48:,.0f} rows/s and {(short+dead)*row*3/48/B:.0f} GB each")

def bad_day(g):                                               # a region dies: 2/3 of the gateways take its 33.3 M phones
    left = g * 2 / 3
    return conns / 3 / left / 10_000, conns / left / M, conns / left * kb / 2**30
if __name__ == "__main__":
    for g in (35, 44, 75, 150, 300):
        s, c, mem = bad_day(g); print(f"  {g:3} gateways: after a region dies {s:5.0f} s until all are back, {c:.2f} M connections and {mem:5.1f} GiB each")
    assert abs(bad_day(150)[0] - 33.3) < .1
    print(f"polling every 5 s: {conns/5/M:.0f} M requests/s for {pout/M:.2f} M messages/s; seconds of downtime at 99.99 %: {30*DAY*1e-4:.0f}; outage 330 min = {330/4.32:.0f} months")
