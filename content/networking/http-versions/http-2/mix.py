# The six answers of step 2 as real frames on a line of 100 Mbit/s. Run: python3 mix.py
import pathlib
import sys
from collections import deque

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from step2 import ORDERS, in_turn, one_after_the_other  # noqa: E402

LINE, PIECE = 100e6, 16_384                                # bits per second, bytes in a full DATA frame
SIZES = {n: 5 if who == "Ana" else count * PIECE for n, (who, count) in ORDERS.items()}


def run(mode):
    waiting = deque((n, deque([min(PIECE, size - at) for at in range(0, size, PIECE)])) for n, size in SIZES.items())
    ms, done, course = 0.0, {}, []
    for stream, size, last in mode(waiting):
        ms += (size + 9) * 8 / LINE * 1000
        course.append((ms, stream, last))
        if last:
            done[ORDERS[stream][0]] = ms
    return done, course


if __name__ == "__main__":
    mixed, course = run(in_turn)
    queue, _ = run(one_after_the_other)
    print("frame  stream  on the line after")
    for i, (ms, stream, last) in enumerate(course[:12], 1):
        print(f"{i:5} {stream:7} {ms:10.2f} ms{'   complete: ' + ORDERS[stream][0] if last else ''}")
    print("\ncomplete after   in turn    one after the other")
    for who in mixed:
        print(f"{who:14} {mixed[who]:7.1f} ms {queue[who]:15.1f} ms")
    assert abs(course[0][0] - 16_393 * 8 / 100_000) < 1e-9
