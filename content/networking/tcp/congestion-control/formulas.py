# The sums of the page that are done by hand, each with its test.
# Run: python3 formulas.py rounds | cubic | loss | card | idle | ss
import math, sys

DATA, WIRE = 1448, 1538                       # bytes of data in a full packet, bytes that it takes on the line
RTT, LINE = 0.200, 1e9                        # Sao Paulo to Frankfurt
FULL = LINE * RTT / 8 / WIRE                  # packets that fill the line

def rounds():
    print("round   begins   window   sent so far   data so far")
    sent = 0
    for n in range(12):
        window = 10 * 2 ** n
        sent += window
        print(f"{n:5} {n * RTT:6.1f} s {window:8,} {sent:13,} {sent * DATA / 1e6:10.1f} MB"
              + ("   the line is full" if window >= FULL else ""))
    assert 10 * 2 ** 10 < FULL < 10 * 2 ** 11 and round(FULL) == 16255

def cubic():
    top, C, keep = 16255, 0.4, 0.7
    K = (top * (1 - keep) / C) ** (1 / 3)
    curve = lambda t: C * (t - K) ** 3 + top
    assert abs(curve(0) - top * keep) < 1e-6 and round(K, 1) == 23.0
    print(f"top {top:,}, after the cut {top * keep:,.0f}, K = {K:.1f} s")
    print("seconds after the loss   CUBIC's window   Reno's window")
    for t in (0, 5, 10, 15, 20, 23, 26, 30, 35, 40):
        print(f"{t:22} {curve(t):16,.0f} {top / 2 + t / RTT:15,.0f}")
    back = top / 2 * RTT
    print(f"Reno is back at the top after {top / 2:,.0f} rounds = {back:,.0f} s = {back / 60:.0f} minutes")

def reno_window(p):  return math.sqrt(1.5 / p)
def cubic_window(p, rtt):                     # RFC 9438, section 5.1, and never less than Reno-friendly
    a, keep = 3 * 0.3 / 1.7, 0.7
    return max((0.4 * 3.7 / 1.2 * rtt ** 3 / p ** 3) ** 0.25, math.sqrt(a * 1.7 / (2 * 0.3 * p)))

def loss():
    print("one loss in      Reno     CUBIC   of the line")
    for p in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        r, c = (min(FULL, w) * DATA * 8 / RTT / 1e6 for w in (reno_window(p), cubic_window(p, RTT)))
        print(f"{1 / p:11,.0f} {r:7.1f} {c:9.1f} Mbit/s {c / 941.5:6.1%}")
    c = cubic_window(1e-3, RTT)
    assert round(c, 2) == 56.05
    print(f"100 MB at 0.1 % loss: CUBIC {100e6 / (c * DATA / RTT):.0f} s, Reno {100e6 / (reno_window(1e-3) * DATA / RTT):.0f} s")
    print(f"to keep the line full Reno may lose one packet in {FULL ** 2 / 1.5 / 1e6:.0f} million")

def card():                                   # the router card of 2012: 10 Gbit/s, 90 ms, packets of 9,000 bytes
    p, rtt, data = 1 / 22000, 0.090, 8948
    print(f"Reno's formula   {reno_window(p) * data * 8 / rtt / 1e6:5.0f} Mbit/s")
    print(f"CUBIC's formula  {cubic_window(p, rtt) * data * 8 / rtt / 1e6:5.0f} Mbit/s")
    print(f"the same loss with packets of 1,500 bytes: {cubic_window(p, rtt) * DATA * 8 / rtt / 1e6:.0f} Mbit/s")

def idle():
    need, window, n = math.ceil(1e6 / DATA), 10, 0
    left = need
    while left > 0:
        left, window, n = left - window, window * 2, n + 1
    print(f"1 MB = {need} packets. Cold, from 10: {n} rounds = {n * RTT:.1f} s. Warm, window {need} or more: 1 round = {RTT} s")
    window, timer, pause, steps = 1280, 0.4, 3.0, 0
    while (pause := pause - timer) > 0 and window > 10:
        window, steps = window // 2, steps + 1
    print(f"a window of 1,280 after a pause of 3 s with a timer of 400 ms: halved {steps} times, {max(10, window)} left")

def ss():
    cwnd, sent, again = 56, 24_000, 24
    send = cwnd * DATA * 8 / RTT
    print("cubic wscale:10,10 rto:401 rtt:200.4/0.6 mss:1448 pmtu:1500 rcvmss:536 advmss:1448")
    print(f"cwnd:{cwnd} ssthresh:49 bytes_sent:{(sent + again) * DATA} bytes_retrans:{again * DATA} bytes_acked:{(sent - cwnd) * DATA}")
    print(f"send {cwnd * DATA * 8 / 0.2004:.0f}bps pacing_rate {1.2 * cwnd * DATA * 8 / 0.2004:.0f}bps delivery_rate {54 * DATA * 8 / 0.2004:.0f}bps")
    print(f"busy:{(sent / 56) * 200.4:.0f}ms unacked:{cwnd} retrans:0/{again} minrtt:200")

if __name__ == "__main__":
    jobs = dict(rounds=rounds, cubic=cubic, loss=loss, card=card, idle=idle, ss=ss)
    if len(sys.argv) != 2 or sys.argv[1] not in jobs:
        sys.exit("python3 formulas.py " + " | ".join(jobs))
    jobs[sys.argv[1]]()
