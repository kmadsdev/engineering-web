# What somebody in the middle learns from the spin bit of QUIC.
# Run: python3 spin.py
# The server repeats the bit of the newest packet it got, the phone sends the opposite of the newest it got.
# The watcher sits next to the server and sees only the packets from the server to the phone.
import heapq

HALF = 100                                             # ms one way

def watch(gap, pause=None, end=3000):                  # a packet every `gap` ms in both directions
    due, seen = [], []
    bit = {"phone": 0, "server": 0}
    for t in range(0, end, gap):
        if pause and pause[0] <= t < pause[1]: continue
        heapq.heappush(due, (t, 1, "phone", None)); heapq.heappush(due, (t, 1, "server", None))
    while due:
        t, _, who, got = heapq.heappop(due)
        if got is not None: bit[who] = got if who == "server" else 1 - got
        else:
            other = "server" if who == "phone" else "phone"
            heapq.heappush(due, (t + HALF, 0, other, bit[who]))
            if who == "server": seen.append((t, bit[who]))
    return seen

def edges(seen): return [t for (t, b), (_, a) in zip(seen[1:], seen) if a != b]

def samples(seen):
    e = edges(seen)
    return [b - a for a, b in zip(e, e[1:])]

if __name__ == "__main__":
    for name, args in (("a packet every 5 ms", (5,)), ("a packet every 70 ms", (70,)),
                       ("every 5 ms, silence from 1,000 to 1,900", (5, (1000, 1900)))):
        print(f"{name:41} {samples(watch(*args))}")
    assert set(samples(watch(5))) == {200}
