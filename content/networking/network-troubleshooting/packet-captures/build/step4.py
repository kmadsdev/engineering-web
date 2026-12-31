# Step 4: the server's clock is wrong. Find out by how much, from the two files alone.
# Run: python3 step4.py 40              the server's clock is 40 ms ahead
#      python3 step4.py 40 120 80       and the way there takes 120 ms, the way back 80
import sys
from step3 import *


def ways(server, client):                                           # the shortest time in each direction, as the clocks tell it
    def times(records):
        return {(p["source"], p["number"]): time for time, frame, _ in records if (p := parse(frame))}
    s, c = times(server), times(client)
    pairs = s.keys() & c.keys()
    return (min(s[k] - c[k] for k in pairs if k[0] != 80), min(c[k] - s[k] for k in pairs if k[0] == 80))


if __name__ == "__main__":
    try:
        if len(sys.argv) not in (1, 2, 4):
            raise ValueError
        ahead, there, back = [int(w) for w in sys.argv[1:]] + [0, 100, 100][len(sys.argv) - 1:]
        if not (-10**6 <= ahead <= 10**6 and 1 <= there <= 1000 and 1 <= back <= 1000):
            raise ValueError
    except ValueError:
        sys.exit("python3 step4.py AHEAD [THERE BACK], whole milliseconds, ways from 1 to 1000")
    there, back = there * 1000, back * 1000
    with tempfile.TemporaryDirectory() as folder:
        log = download(there=there, back=back)
        server, client = map(read, both(folder, log, ahead=ahead * 1000, there=there, back=back))
    to, fro = ways(server, client)
    print(f"client to server: {to / 1000:.1f} ms by the two clocks, server to client: {fro / 1000:.1f} ms")
    print(f"round trip: {(to + fro) / 1000:.1f} ms, whatever the clocks say")
    print(f"the server's clock is ahead by {(to - fro) / 2000:.1f} ms, if both ways take equally long")
    print(f"if they don't, this estimate is off by {(to + fro) / 2000:.1f} ms at most")
