# A call on the same path: three meanings of jitter, the receiver report, and what loss does to a voice.
# Run: python3 call.py jitter     (or report, or rating)
import statistics
import struct
import sys

TRAVEL = [100, 108, 101, 130, 102]          # ms on the way, for five pieces sent 20 ms apart
RESERVE = 40                                # ms that the first piece waits before it's played


def rtp_jitter(travel):
    """Piece -> value after it, in ms. Pieces count in the order in which they arrive (RFC 3550, section 6.4.1)."""
    order = sorted(range(len(travel)), key=lambda n: 20 * n + travel[n])
    value, out = 0.0, {order[0]: 0.0}
    for before, now in zip(order, order[1:]):
        value += (abs(travel[now] - travel[before]) - value) / 16
        out[now] = value
    return out


def rating(loss, robustness):
    """ITU-T G.107, equations 7-1 and 7-29 with all other values at their defaults. loss in percent, independent."""
    return 93.2 - 95 * loss / (loss + robustness)


def report():
    """RTCP receiver report: 250 pieces expected, 3 missing."""
    fraction, clock = 3 * 256 // 250, 48_000
    jitter = int(max(rtp_jitter(TRAVEL).values()) / 1000 * clock)
    head = struct.pack("!BBHI", 0x81, 201, 7, 0x5EED0002)
    return head + struct.pack("!IIIIII", 0x5EED0001, fraction << 24 | 3, 1249, jitter, 0x9A3C8000, int(0.5 * 65536))


def show_jitter():
    print("piece  sent  travels  arrives  plays at  RTP jitter then")
    for n, jitter in rtp_jitter(TRAVEL).items():
        arrives, plays = 20 * n + TRAVEL[n], TRAVEL[0] + RESERVE + 20 * n
        assert arrives <= plays
        print(f"{n + 1:5} {20 * n:5} {TRAVEL[n]:8} {arrives:8} {plays:9} {jitter:13.1f} ms")
    print(f"standard deviation {statistics.pstdev(TRAVEL):.1f} ms, largest minus smallest {max(TRAVEL) - min(TRAVEL)} ms")


def show_report():
    print(report().hex(" ", 4))
    sent, waited = 0x9A3C8000, int(0.5 * 65536)
    arrived = sent + waited + int(0.204 * 65536)            # the sender's clock when the report comes in
    trip = arrived - sent - waited
    print(f"it arrives at {arrived:08x}: {arrived:08x} - {sent:08x} - {waited:08x} = {trip} / 65536 s = {trip / 65.536:.0f} ms")


def show_rating():
    print("loss   missing a minute   gaps hidden   gaps silent")
    for loss in (0, 0.1, 1, 3, 5):
        print(f"{loss:3}% {3000 * loss / 100:14.0f} {rating(loss, 25.1):15.1f} {rating(loss, 4.3):13.1f}")


if __name__ == "__main__":
    shows = {"jitter": show_jitter, "report": show_report, "rating": show_rating}
    if len(sys.argv) != 2 or sys.argv[1] not in shows:
        sys.exit("Which part? python3 call.py jitter (or report, or rating)")
    shows[sys.argv[1]]()
