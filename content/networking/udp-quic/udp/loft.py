# The receive buffer of the page: a burst, pauses, and the 3 %. Run: python3 loft.py, or: python3 loft.py burst
import sys

EACH = 2048 + 256                                           # memory per datagram, whatever its payload
PLACES = 212_992 // EACH
WORK = 0.5                                                  # µs per datagram when the program runs
assert PLACES == 92 and 8_388_608 // EACH == 3640


def lost(size, pause, until=100_000):
    """One datagram lands every µs. The program sleeps for `pause` µs, then reads. Returns: lost in the pause, lost after it."""
    quarter = size // 4                                     # Linux gives read memory back in steps of a quarter of the buffer
    held = new = ready = unpaid = 0                         # places in use; two halves of the queue; read, but not given back
    gone, free_at = [0, 0], pause
    for now in range(1, until + 1):
        while (new or ready) and free_at + WORK <= now:
            if not ready:
                new, ready = 0, new
            ready, unpaid, free_at = ready - 1, unpaid + 1, free_at + WORK
            if unpaid * EACH >= quarter or not ready:
                held, unpaid = held - unpaid, 0
                new, ready = 0, ready + new
        if held and (held + 1) * EACH > size:
            gone[now > pause] += 1
        else:
            if not (new or ready):
                free_at = max(free_at, now)
            held, new = held + 1, new + 1
    return gone


if sys.argv[1:] == ["burst"]:
    inside = 0
    print("    time  what happens                      in the buffer  lost")
    for n in range(1, 101):                                 # datagram n lands at n µs, the program wakes at 10,000 µs
        inside = min(PLACES, n)
        if n in (1, 2, 92, 93, 100):
            print(f"{n:5} µs  datagram {n:3} {'is thrown away' if n > PLACES else 'finds a place':20}{inside:12}{n - inside:7}")
    for read in (1, 92):
        print(f"{10_000 + read * WORK:7.1f} µs  the program has read {read:2}{92 - read:19}{100 - inside:7}")
elif __name__ == "__main__":
    print("    buffer  places  full after  lost in the pause  after it  three pauses a second")
    for size in (212_992, 8_388_608, 23_040_000, 30_720_000):
        places = size // EACH
        asleep, after = lost(size, 10_000)
        assert asleep == max(0, 10_000 - places)            # the sums by hand
        assert not asleep and places > 10_000 or abs(after - size / 4 / EACH * WORK) < 1.5
        print(f"{size:10}{places:8}{places:9} µs{asleep:19}{after:10}{3 * (asleep + after) / 1e4:16.2f} % of all")
