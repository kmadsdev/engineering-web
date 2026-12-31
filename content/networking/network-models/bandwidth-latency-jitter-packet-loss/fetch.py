# The first 100 KB over a new connection from São Paulo to Frankfurt, moment by moment.
# Run: python3 fetch.py       (or with another way in ms, for example: python3 fetch.py 10)
import math
import sys

MSS, FIRST = 1448, 10                       # bytes of data per packet, packets in the first flight (RFC 6928)
RATE, SIZE = 1e9, 100_000                   # line in bit/s, bytes to fetch


def moments(way):
    """(ms, who, what happens, packets now on the line)"""
    out = [(0, "client", "SYN leaves", 1), (way, "server", "SYN is here, the answer leaves", 1),
           (2 * way, "client", "answer is here, TLS hello leaves", 1), (3 * way, "server", "hello is here, certificate leaves", 3),
           (4 * way, "client", "certificate is here, the request leaves", 2)]
    t, left, flight = 5 * way, math.ceil(SIZE / MSS), FIRST
    out.append((t, "server", f"request is here, {flight} packets leave", flight))
    while left > 0:
        now = min(flight, left)
        left, t, flight = left - now, t + way, flight * 2
        if left:
            got = (math.ceil(SIZE / MSS) - left) * MSS
            out.append((t, "client", f"{now} packets are here, {got:,} bytes in all", 0))
            t += way
            out.append((t, "server", f"their receipts are here, {min(flight, left)} packets leave", min(flight, left)))
        else:
            out.append((t, "client", f"{now} packets are here, {SIZE:,} bytes, done", 0))
    return out


if __name__ == "__main__":
    way = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
    room = RATE / 8 * way / 1000 / 1538     # full packets that fit on the line in one direction
    print("     ms  who     what happens                                      on the line   full")
    for t, who, what, packets in moments(way):
        print(f"{t:7.0f}  {who:7} {what:50} {packets:10} {packets / room:7.2%}")
    print(f"To push out all {math.ceil(SIZE / MSS)} packets takes {math.ceil(SIZE / MSS) * 1538 * 8 / RATE * 1000:.2f} ms. One direction has room for {room:,.0f}.")
