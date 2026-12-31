# The numbers of the page: retransmission times, setup cost, clocks, cookies, floods.
# Run: python3 arithmetic.py          figures/draw.py reads the same functions
from itertools import accumulate

SYN_OLD = list(accumulate(2**i for i in range(7)))              # Linux before 6.5
SYN_NEW = list(accumulate([1] * 4 + [2**i for i in range(7)]))  # Linux since 6.5
SYN_ACK = list(accumulate(2**i for i in range(6)))
SYN_ACK_FULL = list(accumulate(2**i for i in range(3)))         # queue half full
KM, RTT = 9_800, 200.0               # reference path: distance, round trip in ms
TRIPS = {"TLS 1.2": 4, "TLS 1.3": 3, "QUIC": 2, "open connection": 1}


def first_byte(km, trips):
    """ms until the first byte of the answer, on a path with the detours of the reference path"""
    return trips * RTT * km / KM


def waiting(rate, life, seconds):
    """half-open connections after so many seconds, if none of them is ever finished"""
    return rate * min(seconds, life)


def rounds(segments, window):
    """round trips until so many segments are sent, if the window doubles each time"""
    n = 0
    while segments > 0:
        segments, window, n = segments - window, window * 2, n + 1
    return n


if __name__ == "__main__":
    for name, times in (("Linux SYN before 6.5", SYN_OLD), ("Linux SYN since 6.5 ", SYN_NEW),
                        ("Linux SYN-ACK       ", SYN_ACK), ("SYN-ACK, half full  ", SYN_ACK_FULL)):
        print(f"{name}: sent again at {times[:-1]} s, gives up at {times[-1]} s")
    print("one of 2 packets lost:", round((1 - 0.999**2) * 100, 4), "%")

    print("\nms to the first byte   " + "".join(f"{name:>17}" for name in TRIPS))
    for km in (50, 500, 2_000, 6_549, KM):
        print(f"{km:>6} km, trip {first_byte(km, 1):5.1f}  "
              + "".join(f"{first_byte(km, trips):17.0f}" for trips in TRIPS.values()))

    assert round(3 * 2_000 / KM * RTT) == 122 == round(first_byte(2_000, 3))
    print("30 KB = 21 segments, from 10:", rounds(21, 10), "round trips; from 1:", rounds(21, 1))
    print("half-open at 1,000 honest connections/s:", round(waiting(1_000, RTT / 1000, 60)))

    print("\nISN clock 4 us:", round(2**32 * 4e-6 / 3600, 2), "h;  2^18 per s:",
          round(2**32 / 2**18 / 3600, 2), "h;  64 ns:", round(2**32 * 64e-9, 1), "s")
    print("64 ns per byte:", round(8 / 64e-9 / 1e6), "Mbit/s")
    print("window 65,535 B, 200 ms:", round(65535 * 8 / 0.2 / 1e6, 2), "Mbit/s")

    valid = 2 * 4                                # 2 minutes x 4 table entries
    print("\ncookie guess: 1 in", 2**32 // valid, "=", round(2**32 / valid / 1e6), "s at 1M ACK/s")
    print("TS bits for window scale 7, SACK, no ECN:", bin(0 << 5 | 1 << 4 | 7))
    print("Panix, 50 SYN/s, 75 s:", waiting(50, 75, 600), "half-open; 8 places full after",
          8 / 50, "s")
    print("1M SYN/s x 63 s x 320 B:", round(waiting(1e6, 63, 600) * 320 / 1e9, 1), "GB")
    print("4096 slots:", 4096 * 320 / 2**20, "MiB, full after", 4096 / 1e6 * 1e3, "ms,",
          "kept full by", round(4096 / 63), "or", round(4096 / 7), "SYN/s")
    for name, frame in (("SYN with 20 B of options", 98), ("shortest frame", 84)):
        print(f"{name}: {10e9 / 8 / frame / 1e6:.2f} M/s on 10 Gbit/s")
    for name, rate in (("INPUT", 0.608), ("raw", 1.688), ("tc", 1.8), ("XDP", 10.1)):
        print(f"  CPUs to drop 14.88 M/s in {name}: {14.88 / rate:.1f}")
