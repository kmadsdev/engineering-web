# How Linux 6.18 lets a receive buffer grow: the rule of tcp_rcvbuf_grow(), once per round trip, on the reference path.
# Run: python3 grow.py             (a fast reader, a slow reader, and a program that set the buffer itself)
# Left out: losses, the slow opening of the first windows (rcv_ssthresh), and that a kernel looks more than once per trip.
SEGMENT, PER_PACKET = 1448, 2304                       # data in a full packet, and the memory it takes
RATIO = SEGMENT * 256 // PER_PACKET                    # Linux keeps the share as x/256
CAP = 32 << 20                                         # tcp_rmem, third value
PATH = int(1e9 * 0.2 / 8 * 1448 / 1538)                # bytes of data that fit on the way


def trips(reader, fixed=None, cap=CAP, n=14):
    """reader = bytes that the program reads per round trip. Yields trip, buffer, window, sent, unread."""
    buffer, record, lying = fixed or 131_072, 10 * SEGMENT, 0
    for trip in range(1, n + 1):
        window = min(buffer * RATIO // 256, 65_535 if trip == 1 else 1 << 30)
        sent = min(10 * SEGMENT * 2 ** (trip - 1), max(0, window - lying), PATH)   # the network allows twice as much each trip
        copied = min(lying + sent, reader)
        lying += sent - copied
        yield trip, buffer, window, sent, lying
        copied -= lying                                # what still lies there doesn't count
        if copied > record and not fixed:
            want = 2 * copied
            want += 2 * (want * (copied - record) // record)
            record = copied
            buffer = max(buffer, min(want * 256 // RATIO, cap))


if __name__ == "__main__":
    print(f"usable share of the buffer: {RATIO}/256 = {RATIO / 256:.1%}. The path holds {PATH:,} bytes")
    print("            fast reader            10 MB/s reader       buffer set to 425,984")
    print("trip     window       sent        window       sent        window       sent")
    for fast, slow, own in zip(trips(1 << 30), trips(2_000_000), trips(1 << 30, fixed=425_984)):
        print(f"{fast[0]:4} " + "   ".join(f"{r[2]:10,} {r[3]:10,}" for r in (fast, slow, own)))
    assert fast[2] == CAP * RATIO // 256 == 20_971_520 and own[3] == 266_240
    print(f"at the end: {fast[3] * 8 / 0.2 / 1e6:.0f}, {slow[3] * 8 / 0.2 / 1e6:.0f} and {own[3] * 8 / 0.2 / 1e6:.1f} Mbit/s")
    print(f"unread at the 10 MB/s reader: {slow[4]:,} bytes = {slow[4] / 10e6:.1f} s of reading")
