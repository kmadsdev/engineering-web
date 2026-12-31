# Three downloads of 40 pieces as time and bytes, read back from capture files taken at the server.
# Run: python3 shapes.py
import os
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import *


def full_window():
    """The client has room for 20 pieces, and its program reads nothing until 1,300 ms. The probes of the server are left out."""
    room, book, ask = 228 * 128, [], C0 + 1 + len(REQUEST)

    def flight(first, last, time):
        for n in range(first, last + 1):
            t = time + GAP * (n - first)
            data = ANSWER[SIZE * (n - 1):SIZE * n]
            book.append((t, packet(SERVER, CLIENT, S0 + 1 + SIZE * (n - 1), ask, 0x10, data)))
            if n % 2 == 0:
                left = room - SIZE * n if n <= 20 else room
                left = left // 128 if left >= SIZE else 0
                book.append((t + 2 * WAY, packet(CLIENT, SERVER, ask, S0 + 1 + SIZE * n, 0x10, window=left)))
    flight(1, 10, 420050)
    flight(11, 20, 620050)
    book.append((1_400_000, packet(CLIENT, SERVER, ask, S0 + 1 + SIZE * 20, 0x10, window=228)))
    flight(21, 40, 1_400_020)
    return sorted(book, key=lambda line: line[0])


def curves():
    result = {}
    books = {"healthy": notebooks(download(lost=()))[0], "with loss": notebooks(download())[0], "window full": full_window()}
    with tempfile.TemporaryDirectory() as folder:
        for name, book in books.items():
            file = os.path.join(folder, "shape.pcap")
            write(file, book)
            lines = [(t % 60_000_000 / 1000, parse(f)) for t, f, _ in read(file)]
            sent = [(t, (p["seq"] - S0 - 1 + p["length"]) / 1000) for t, p in lines if p["source"] == 80 and p["length"]]
            seen = [(t, (p["ack"] - S0 - 1) / 1000, p["window"] * 128 / 1000) for t, p in lines
                    if p["source"] != 80 and p["ack"] > S0 + 1]
            result[name] = sent, seen
    return result


if __name__ == "__main__":
    for name, (sent, seen) in curves().items():
        high, again = 0, 0
        for t, end in sent:
            again += end <= high
            high = max(high, end)
        waits = max((b[0] - a[0], a[0]) for a, b in zip(sent, sent[1:]))
        print(f"{name:12} {len(sent)} pieces sent from {sent[0][0]:.0f} to {sent[-1][0]:.0f} ms, {again} below the highest one, "
              f"longest pause {waits[0]:.0f} ms from {waits[1]:.0f}, smallest window {min(s[2] for s in seen):.0f} KB")
