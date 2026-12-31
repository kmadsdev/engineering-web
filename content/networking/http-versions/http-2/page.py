# One page over a line of 200 ms: 30,000 bytes of HTML, then 40 files of 29,250 bytes. Run: python3 page.py
# Left out: loss, the time that servers think, 10 ms to put 1.2 MB on a line of 1 Gbit/s, the acknowledgments of small packets.
RTT, MSS, FIRST = 0.2, 1448, 10                            # seconds, bytes per packet, packets in the first round
HTML, FILES, SIZE, SETUP = 30_000, 40, 29_250, 2           # SETUP: TCP and TLS 1.3, one round trip each
FRAMES = 2 * 9 + 9 + 11                                    # bytes on top of each file: two DATA frames, one HEADERS frame


def rounds(size, window, line=None):
    """Round trips until size bytes are there, the bytes after each, and TCP's window afterwards."""
    here, course = 0, []
    while here < size:
        step = window * MSS if line is None else min(window * MSS, line)
        here, window = min(size, here + step), window * 2
        course.append(here)
    return course, window


def http1(connections):
    """The first connection fetches the HTML. Each connection brings one file per round trip as soon as its window is 21 packets."""
    if connections == 1:
        return SETUP + len(rounds(HTML, FIRST)[0]) + FILES
    ready = SETUP + 2                                      # the HTML came in two rounds
    free = [ready] + [ready + SETUP] * (connections - 1)
    windows = [4 * FIRST] + [FIRST] * (connections - 1)
    for _ in range(FILES):
        i = min(range(connections), key=lambda n: (free[n], n))
        course, windows[i] = rounds(SIZE, windows[i])
        free[i] += len(course)
    return max(free)


def http2(line=None):
    html, window = rounds(HTML, FIRST, line)
    course, _ = rounds(FILES * (SIZE + FRAMES), window, line)
    return SETUP + len(html) + len(course), course


def files_done(course):
    """Whole files after each round, if they come one after the other, and if they take turns piece by piece."""
    one = [here // (SIZE + FRAMES) for here in course]
    turns, half = [], FILES * (16_384 + 9 + 20)            # in turn: 40 first halves, then 40 second halves
    for here in course:
        turns.append(max(0, min(FILES, (here - half) // (SIZE + FRAMES - 16_413))) if here > half else 0)
    return one, turns


if __name__ == "__main__":
    print("way to fetch the page                    round trips   seconds")
    for name, trips in (("HTTP/1.1, 1 connection", http1(1)), ("HTTP/1.1, 6 connections", http1(6)), ("HTTP/1.1, 12 connections", http1(12)),
                        ("HTTP/2, window of the line 65,535", http2(65_535)[0]), ("HTTP/2, window of the line 15 MiB", http2(15 << 20)[0])):
        print(f"{name:40} {trips:11} {trips * RTT:9.1f}")
    assert (http1(1), http1(6), http1(12)) == (44, 14, 11)  # the numbers of the page about HTTP/1.1
    total, course = http2(15 << 20)
    one, turns = files_done(course)
    print("\nms      bytes of the files   whole files, one after the other   whole files, in turn")
    for i, here in enumerate(course):
        print(f"{(total - len(course) + i + 1) * 200:5} {here:19,} {one[i]:20} {turns[i]:26}")
    for name, done in (("one after the other", one), ("in turn", turns)):
        ms = sum((done[i] - (done[i - 1] if i else 0)) * (total - len(course) + i + 1) * 200 for i in range(len(done))) / FILES
        print(f"a file is there on average after {ms:,.0f} ms, {name}")
