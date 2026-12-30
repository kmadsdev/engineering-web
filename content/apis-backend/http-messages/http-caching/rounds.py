"""Time from the request to the whole answer, for the first request on an open connection:
TCP sends 14,600 B, then twice as much each round trip.
80 ms round trip, 50 Mbit/s, headers 300 B. Run: python3 rounds.py"""
RTT, RATE, HEAD, FIRST = 0.080, 50e6 / 8, 300, 14_600

def rounds(size):
    n, sent = 0, 0
    while sent < size:
        sent += FIRST * 2 ** n
        n += 1
    return n

def ms(size):
    return 1000 * (rounds(size) * RTT + size / RATE)

if __name__ == "__main__":
    # by hand: 300 + 26,210 = 26,510 B, 14,600 are too few, 14,600 + 29,200 are enough: 2 x 80 ms + 4.2 ms
    assert rounds(HEAD + 26_210) == 2 and round(ms(HEAD + 26_210), 1) == 164.2
    print("body            200, whole      304      304 saves")
    for name, body in (("one product", 37), ("GitHub's repository", 5_107), ("14 kB page", 14_000), ("100 orders", 26_210),
                       ("script", 200_000), ("photo", 1_000_000)):
        full, short = ms(HEAD + body), ms(HEAD)
        print("%-20s %7.1f ms %7.1f ms %7.1f ms  %4.1f %%" % (name, full, short, full - short, 100 * (full - short) / full))
    full, short, open_ = ms(HEAD + 26_210), ms(HEAD), 2000 * RTT      # opening: one round trip for TCP, one for TLS 1.3
    print("100 orders, and the connection has to be opened first: %.1f ms and %.1f ms, 304 saves %.1f %%" % (
        open_ + full, open_ + short, 100 * (full - short) / (open_ + full)))
