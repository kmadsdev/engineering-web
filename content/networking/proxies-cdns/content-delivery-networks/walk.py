# photo-42.jpg from Frankfurt to Sao Paulo, counted in round trips. Run: python3 walk.py, or python3 walk.py steps
# Left out: DNS, loss, waiting in routers, and the 1.6 ms that 200 KB take on a line of 1 Gbit/s.
import sys

PHOTO, FIRST, FAR, NEAR, DISK = 200_000, 10 * 1448, 200.0, 5.0, 0.1   # bytes, bytes, ms, ms, ms


def rounds(size, window=FIRST):
    """How many round trips a new TCP connection needs for the data: the window doubles each time."""
    n = 0
    while size > 0:
        size, window, n = size - window, 2 * window, n + 1
    return n


def deliver(first_byte_leaves, trip):
    """Photo complete at the visitor, if all bytes are ready when the first one leaves."""
    return first_byte_leaves + trip / 2 + (rounds(PHOTO) - 1) * trip


hello = 2 * NEAR + NEAR / 2                         # TCP and TLS to the edge, then the request travels
direct = 2 * FAR + FAR / 2 + FAR / 2 + (rounds(PHOTO) - 1) * FAR
cold = hello + 2 * FAR + rounds(PHOTO) * FAR + NEAR / 2          # each piece is passed on as it comes
WAYS = [("without a CDN", 3 * FAR, direct),
        ("first visitor, no connection yet", hello + 3 * FAR + NEAR / 2, cold),
        ("first visitor, connection open", hello + FAR + NEAR / 2, deliver(hello + FAR, NEAR)),
        ("second visitor, from the disk", hello + DISK + NEAR / 2, deliver(hello + DISK, NEAR)),
        ("after the date: still valid?", hello + FAR + DISK + NEAR / 2, deliver(hello + FAR + DISK, NEAR)),
        ("API call without a CDN", 3 * FAR, 3 * FAR),
        ("API call through the edge", hello + FAR + NEAR / 2, hello + FAR + NEAR / 2)]

# the slow motion: three visitors, each on a clock of their own
STEPS = [(0, "Rosa", "greets GRU1"), (2 * NEAR, "Rosa", "connection and encryption stand"), (hello, "Rosa", "request at GRU1: nothing there"),
         (hello + FAR / 2, "Rosa", "request in Frankfurt"), (hello + FAR, "Rosa", "photo at GRU1: stored and passed on"),
         (WAYS[2][2], "Rosa", "photo complete"),
         (hello, "Tomé", "request at GRU1: there it is"), (WAYS[3][2], "Tomé", "photo complete"),
         (hello, "Uli", "request at GRU1: past its date"), (hello + FAR, "Uli", "Frankfurt's answer: still valid"), (WAYS[4][2], "Uli", "photo complete")]

if __name__ == "__main__":
    if sys.argv[1:] == ["steps"]:
        for ms, who, what in STEPS:
            print(f"{ms:6.1f} ms  {who:5} {what}")
        sys.exit()
    print(f"round trips for {PHOTO:,} bytes on a new connection: {rounds(PHOTO)}")
    print(f"{'':34}{'first byte':>10}{'complete':>10}")
    for name, first, done in WAYS:
        print(f"{name:34}{first:7.1f} ms{done:7.1f} ms")
    assert rounds(PHOTO) == 4 and direct == 1200 and cold == 1215
