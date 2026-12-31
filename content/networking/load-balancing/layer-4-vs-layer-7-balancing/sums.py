# The sums of the reference service. Run: python3 sums.py
from math import ceil
REQ, NEW, LIFE, IN, OUT, MSS = 100_000, 10_000, 100, 1_000, 29_250, 1_448
conns = NEW * LIFE
seg = ceil(OUT / MSS); acks = ceil(seg / 2); setup = 6              # SYN, ACK, ClientHello, Finished, FIN, last ACK
pps_in = REQ * (1 + acks) + NEW * setup
pps_out = REQ * seg + NEW * 5                                       # SYN-ACK, 2 for certificate and Finished, ACK, FIN
def line(name, value): print(f"{name:<52}{value}")
line("requests at work at any moment", f"{REQ * 5 / 1000:,.0f}, {REQ * 5 / 1000 / 40} per backend")
line("open client connections", f"{conns:,}, {conns // 12:,} per proxy")
busy = REQ / 480 * 0.005                                            # one of 12 x 40 pairs of proxy and backend
def full(n):                                                        # Erlang C: all n kept connections are busy, chance arrivals
    term, below = 1.0, 0.0
    for k in range(n): below += term; term *= busy / (k + 1)
    top = term * n / (n - busy)
    return top / (below + top)
line("busy connections of one proxy to one backend", f"{busy:.2f} on average")
line("all kept ones busy, if 2, 3 or 4 are kept", ", ".join(f"{full(n):.0%}" for n in (2, 3, 4)))
line("traffic in, bytes of requests", f"{REQ * IN * 8 / 1e9:.1f} Gbit/s")
line("traffic out, bytes of answers", f"{REQ * OUT * 8 / 1e9:.1f} Gbit/s, {OUT / IN:.0f} times as much")
line("packets in", f"{pps_in / 1e6:.2f} million/s, {pps_in / 4 / 1e6:.2f} per node, {pps_in / 3 / 1e6:.2f} if one is lost")
line("packets out", f"{pps_out / 1e6:.2f} million/s, never seen by layer 4 with direct return")
line("layer 4 memory, 320 bytes per connection", f"{conns * 320 / 1e6:.0f} MB in all, {conns * 320 / 4e6:.0f} MB per node")
line("layer 7 memory, sockets of 3,200 bytes", f"{conns * 3200 / 1e9:.1f} GB in all, {conns * 3200 / 12e6:.0f} MB per proxy")
line("one buffer of 16 KB for each idle connection too", f"{conns * (3200 + 16384) / 1e9:.1f} GB in all")
line("proxy cores for HTTP at 31,875 requests/s each", f"{REQ / 31_875:.1f}")
print("the same with 100 times the load")
line("packets in", f"{pps_in / 1e4:.0f} million/s = {ceil(pps_in * 100 / 5e6)} nodes at 5 million/s")
line("traffic out", f"{REQ * OUT * 8 / 1e10:.2f} Tbit/s = {ceil(REQ * OUT * 800 / 12.5e9)} proxies at 12.5 Gbit/s")
line("nodes without direct return, both ways to send on", f"{REQ * (IN + OUT) * 8 / 1e10:.2f} Tbit/s = {ceil(REQ * (IN + OUT) * 800 / 12.5e9)} nodes")
line("proxy cores for HTTP", f"{REQ * 100 / 31_875:.0f}")
assert conns == 1_000_000 and seg == 21 and acks == 11 and 2_040_000 / 64 == 31_875
