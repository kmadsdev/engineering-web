# Step 4, break it: the streams share a table for their headers, and the shared line is back.
# Run: python3 step4.py 1          python3 step4.py 1 plain
import sys
from step1 import PICTURES, hand_out, picture
from step2 import DESIGNS, arrivals, done
from typed import numbers

# Packet 1 also carries a piece of the encoder stream, a new entry of the table: "62 = server: photos". The headers of pictures 2 to 6
# say only "62". They stand at the start of each picture, so without the entry none of it can be used.
connection, line = DESIGNS["streams"]


def with_table(lost):
    arrived = arrivals(lost, connection)
    handed = hand_out(arrived, line)
    return {n: max(t, arrived[1]) for n, t in handed.items()}


if __name__ == "__main__":
    plain = sys.argv[-1] == "plain"                   # plain: every header is written out in full
    lost = numbers(sys.argv[1:len(sys.argv) - plain] or ["1"])
    handed = hand_out(arrivals(lost, connection), line) if plain else with_table(lost)
    print("headers written out" if plain else "headers point into the table")
    for p in range(1, PICTURES + 1):
        first = next(n for n in sorted(handed) if picture(n) == p)
        print(f"  picture {p}: first bytes usable at {handed[first]:5.1f} ms, complete at {done(handed)[p - 1]:5.1f} ms")
