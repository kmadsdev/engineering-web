# What a window allows on a long and on a short path, what small segments cost, and when a sender asks.
# Run: python3 limits.py rates      python3 limits.py crumbs      python3 limits.py questions
import sys

RTT, LINE, DATA_SHARE = 0.2, 1e9, 1448 / 1538          # 200 ms, 1 Gbit/s, and the part of a full packet that is data
USABLE = 160 / 256                                     # the share of the buffer that Linux offers, with 2,304 bytes per packet (grow.py)
MOST = LINE * DATA_SHARE                               # 941 Mbit/s


def rates():
    rows = [("no window scale", 65_535),
            ("SO_RCVBUF, kernel 6.6 to 6.17", 2 * 212_992 * USABLE),
            ("OpenSSH's own window", 2 * 2**20),
            ("6 MiB of buffer", 6 * 2**20 * USABLE),
            ("Oda's board", 30 * 208_512),
            ("32 MiB of buffer", 32 * 2**20 * USABLE),
            ("enough for the path", MOST * RTT / 8)]
    print("window                          bytes   200 ms: Mbit/s   of 941   10 GB take   0.5 ms: Mbit/s")
    for name, window in rows:
        far = min(MOST, window * 8 / RTT)
        near = min(MOST, window * 8 / 0.0005)
        seconds = 10e9 * 8 / far
        time = f"{seconds / 3600:.1f} h" if seconds > 5400 else f"{seconds / 60:.1f} min"
        print(f"{name:29} {window:10,.0f} {far / 1e6:12.1f} {far / MOST:11.1%} {time:>10} {near / 1e6:14.0f}")
    assert round(65_535 * 8 / 0.2 / 1e6, 2) == 2.62 and round(MOST * RTT / 8 / 1e6, 1) == 23.5


def crumbs():
    print("data per segment   bytes on the line   data share   line bytes for 1,448 bytes of data")
    for data in (1, 10, 100, 1448):
        line = max(data + 20 + 32, 46) + 14 + 4 + 8 + 12   # IP, TCP with time stamps, Ethernet, preamble, gap
        print(f"{data:16,} {line:19,} {data / line:12.1%} {1448 / data * line:22,.0f}")
    assert 1448 * 91 == 131_768


def questions(first=0.2, rtt=0.0005, end=5.083 - 35 / 60, cap=120):
    """Linux: the first question after the retransmission timeout, at least 200 ms, then twice as long, at most 120 s."""
    now, wait, number, answered = 0.0, first, 0, -1.0
    print("question   sent after   waited   window in the answer")
    while True:
        now, number = now + wait, number + 1
        is_open = now >= end
        silent = 0 <= now - answered < 0.5 and number > 1       # a Linux receiver answers one empty probe per 500 ms
        print(f"{number:8} {now:10.2f} s {wait:6.1f} s   {'no answer' if silent else 'open' if is_open else '0'}")
        if is_open and not silent:
            break
        if not silent:
            answered = now = now + rtt                  # the next wait counts from the answer, if there is one
        wait = min(cap, wait * 2)
    print(f"the board was free after {end:.2f} s, so {now - end:.2f} s were lost")
    waits = [min(cap, first * 2**k) for k in range(16)]
    print(f"if no answer comes at all, it gives up after 15 questions and {sum(waits):.1f} s")
    assert number == 5 and abs(sum(waits) - 924.6) < 0.01


if __name__ == "__main__":
    what = {"rates": rates, "crumbs": crumbs, "questions": questions}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    if not what:
        sys.exit("Say rates, crumbs or questions.")
    what()
