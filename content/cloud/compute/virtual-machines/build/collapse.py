from collections import deque

HOSTS, PER_SECOND, LIMIT = 60_000, 100, 300         # invented numbers

def renew(skip_dead, until):
    """How many hosts have a lease after `until` seconds? All ask at second 0."""
    line, now, done = deque([0] * HOSTS), 0, 0      # in the line: when was it sent
    while line and now < until * PER_SECOND:        # the clock counts hundredths of a second
        sent = line.popleft()
        if now - sent >= LIMIT * PER_SECOND:        # the host has given up on this one
            line.append(sent + LIMIT * PER_SECOND)  # and sent a new one back then
            if skip_dead:
                continue                            # a look at the clock costs nothing
        else:
            done += 1
        now += 1
    return done

if __name__ == "__main__":
    print("after      works on everything   skips what's too old")
    for minutes in (5, 10, 60):
        a, b = (renew(skip, minutes * 60) for skip in (False, True))
        print(f"{minutes:>3} min {a:>18,} {b:>22,}")
