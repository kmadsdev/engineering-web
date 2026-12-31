# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3)
import sys
from step1 import TOTAL, hand_out, picture
from step2 import DESIGNS, arrivals, done


def one():                                            # packet 400 instead of packet 40
    for name in ("one connection", "streams"):
        connection, line = DESIGNS[name]
        arrived = arrivals({400}, connection)
        handed = hand_out(arrived, line)
        waiting = [n for n in arrived if handed[n] > arrived[n]]
        print(f"{name:15} packet 400 arrives at {arrived[400]:.1f} ms, {len(waiting)} packets wait, complete at", *done(handed))


def two():                                            # ten and a hundred times as fast, all 420 packets may be on the way
    for pace in (0.5, 0.05, 0.005):
        connection, line = DESIGNS["one connection"]
        clean, lossy = (done(hand_out(arrivals(lost, connection, pace), line))[5] for lost in ((), {40}))
        print(f"a packet every {pace:5} ms: picture 6 complete at {clean:6.2f} ms, with the loss at {lossy:6.2f} ms, {lossy - clean:6.2f} later")
    first_ack = 20 * 0.05 + 200                       # with only 400 on the way, packet 420 waits for the confirmation of 20
    print(f"0.05 ms, but only 400 on the way: complete at {first_ack + 100:.2f} ms, with the loss at {max(first_ack + 100, 302.15):.2f} ms")


def three():                                          # nobody waits: each packet is its own line
    arrived = arrivals({40}, lambda n: 0)
    handed = hand_out(arrived, lambda n: n)
    print("packets that wait below:", sum(handed[n] > arrived[n] for n in arrived))
    early = [n for n in range(41, TOTAL + 1) if picture(n) == 4]
    print("packets of picture 4 that the program gets before packet 40:", len(early), "=", f"{len(early) * 1448:,} bytes")
    print("picture 4 complete at", done(handed)[3], "ms")


if __name__ == "__main__":
    {"1": one, "2": two, "3": three}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit("1, 2 or 3?"))()
