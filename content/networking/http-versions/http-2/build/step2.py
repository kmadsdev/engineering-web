# Step 2: one line, six baskets. Run: python3 step2.py mixed (or: python3 step2.py queue)
import sys
from collections import deque
from step1 import DATA, END_STREAM, cut, frame

ORDERS = {1: ("Ben", 100), 3: ("Ana", 1), 5: ("Carl", 2), 7: ("Dora", 2), 9: ("Emil", 2), 11: ("Fay", 2)}    # pieces of 3 words


def one_after_the_other(waiting):
    while waiting:
        stream, pieces = waiting[0]
        yield stream, pieces.popleft(), not pieces
        if not pieces:
            waiting.popleft()


def in_turn(waiting):
    while waiting:
        stream, pieces = waiting.popleft()
        yield stream, pieces.popleft(), not pieces
        if pieces:
            waiting.append((stream, pieces))              # back to the end of the line


if __name__ == "__main__":
    mode = {"mixed": in_turn, "queue": one_after_the_other}[sys.argv[1] if len(sys.argv) > 1 else "mixed"]
    waiting = deque((n, deque(f"piece {i + 1} for {who}".encode() for i in range(count))) for n, (who, count) in ORDERS.items())
    baskets, buffer, second, order = {n: [] for n in ORDERS}, bytearray(), 0, []
    for stream, text, last in mode(waiting):              # the wire carries one piece a second
        buffer += frame(DATA, END_STREAM if last else 0, stream, text)
        second += 1
        for _, flags, n, payload in cut(buffer):
            baskets[n].append(payload)
            order.append(n)
            if flags & END_STREAM:
                print(f"second {second:3}: {ORDERS[n][0]} has everything, {len(baskets[n])} pieces")
    print("on the wire:", *order[:14], "...")
