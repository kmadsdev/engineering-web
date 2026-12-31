# A page of 41 files over HTTP/1.1, counted in round trips.
# Run: python3 page.py [round trip in ms]     prints the totals, and what a connection costs per request
# Model: a connection costs 2 round trips (TCP, TLS 1.3), the send window starts at 10 segments and doubles,
# no loss, no time in the server, and the browser asks for the 40 files when it has the whole HTML.
import sys

RTT = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 200
MSS, SETUP, HTML, FILE, FILES = 1448, 2, 30_000, 29_250, 40

def rounds(size, window):
    segments, n = -(-size // MSS), 0
    while segments > 0:
        segments, window, n = segments - window, window * 2, n + 1
    return n, window

def load(connections, reuse=True):
    """The bars of the waterfall: (connection, file, start, first byte asked, end), in round trips."""
    n, window = rounds(HTML, 10)
    bars = [(0, 0, 0, SETUP, SETUP + n)]
    ready = SETUP + n
    lines = [[ready, window if reuse else 0] for _ in range(1)] + [[ready, 0] for _ in range(connections - 1)]
    for file in range(1, FILES + 1):
        c = min(range(connections), key=lambda i: lines[i][0])
        start, window = lines[c]
        asked = start if window else start + SETUP
        n, window = rounds(FILE, window or 10)
        lines[c] = [asked + n, window if reuse else 0]
        bars.append((c, file, start, asked, asked + n))
    return bars

def total(bars):
    return max(bar[4] for bar in bars)

def per_request(n):                             # small answers: one round trip each, one setup for all
    return RTT + SETUP * RTT / n

if __name__ == "__main__":
    print(f"30 KB of HTML, then {FILES} files of 29,250 bytes, round trip {RTT} ms\n")
    print("connections                round trips   seconds")
    for text, count, reuse in (("1, new one for each file", 1, False), ("6, new one for each file", 6, False),
                               ("1, kept", 1, True), ("2, kept", 2, True), ("6, kept", 6, True), ("12, kept", 12, True)):
        n = total(load(count, reuse))
        print(f"{text:26} {n:11}   {n * RTT / 1000:7.1f}")
    print("\nrequests on one connection   ms per request")
    for n in (1, 2, 5, 10, 100, 1000):
        print(f"{n:26}   {per_request(n):14.1f}")

assert rounds(HTML, 10)[0] == 2                              # 21 segments: 10 + 11
assert total(load(1, False)) == 4 + 40 * 4                   # each file: 2 for the setup, 2 for 21 segments
assert total(load(1)) == 4 + 40 * 1                          # the window is large enough now
assert total(load(6)) == 4 + 4 + 6                           # until 8: 4 files on the old line, 5 on new ones, 31 left / 6
assert total(load(2)) == 4 + 4 + 18                          # until 8: 4 + 1, then 35 left / 2
