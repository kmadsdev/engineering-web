# How long does it take to read 7 days again, while new clicks keep coming? Run: python3 replay.py
OLD, NEW = 7e9, 1e9 / 86_400                    # clicks in the log, new clicks per second

def seconds(speed):                             # the reader comes nearer by speed - NEW clicks each second
    return OLD / (speed - NEW) if speed > NEW else None

def played(speed, step=1.0):                    # the same, played second by second: is the end ever reached?
    read, end, t = 0.0, OLD, 0
    while read < end:
        read, end, t = read + speed * step, end + NEW * step, t + step
    return t

def text(s):
    return "never" if s is None else "%.1f days" % (s / 86_400) if s >= 48 * 3600 else "%.1f hours" % (s / 3600)

if __name__ == "__main__":
    for speed in (10_000, 11_574, 12_000, 15_000, 20_000, 50_000, 100_000, 640_000):
        s = seconds(speed)
        print("%7d clicks/s: %s" % (speed, text(s)), "" if s is None else "= %.0f s" % s)
    shared = OLD / (50_000 - 2 * NEW)           # the old index on the same servers takes its share
    print("  50000 clicks/s, shared with the old index: %s = %.0f s" % (text(shared), shared))
    for speed in (20_000, 50_000, 640_000):
        assert abs(played(speed) - seconds(speed)) < 2
    assert round(7e9 / 8_425.926) == round(seconds(20_000))
