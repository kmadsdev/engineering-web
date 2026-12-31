# Load time of a page of 2,862 KB over one connection (TCP + TLS 1.3), without loss and without time to compute.
# Run: python3 pageload.py
SIZE, MSS = 2_862_000, 1448


def seconds(mbit, trip):
    """trip = round trip in s. The window doubles until it fills the path, then the line sets the pace."""
    rate = mbit * 1e6 / 8 * 1448 / 1538     # bytes of data per second
    rounds, window, got = 3, 10 * MSS, 0    # two round trips to connect, one until the first flight is here
    while got + window < SIZE and window < rate * trip:
        got, window, rounds = got + window, window * 2, rounds + 1
    return rounds * trip + min((SIZE - got) / rate, SIZE / rate)


if __name__ == "__main__":
    print("  Mbit/s   200 ms   100 ms    20 ms")
    for mbit in (5, 10, 25, 50, 100, 1000):
        print(f"{mbit:8} " + " ".join(f"{seconds(mbit, trip):6.1f} s" for trip in (0.2, 0.1, 0.02)))
