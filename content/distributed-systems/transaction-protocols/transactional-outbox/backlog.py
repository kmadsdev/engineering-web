# The broker is away for two hours: how many events wait, and how long the relay needs afterwards. Run: python3 backlog.py
CALL, FLUSH, SEND, BYTES = 0.5, 0.9, 3.0, 1195        # ms: call, flush, broker's yes. Bytes per row with its key, from growth.py
EVENING, PEAK, AWAY = 30 * 4, 463, 2 * 3600           # events a second, seconds
one = 1000 / (SEND + CALL + FLUSH)                    # send, wait, delete, commit
many = 100 * 1000 / (CALL + SEND + CALL + FLUSH)      # read 100, send them together, delete them together
GENTLE = 2000                                         # a limit that the receivers can stand

def catch_up(waiting, arrivals, pace):
    return waiting / (pace - arrivals) if pace > arrivals else None

def words(s):
    return "never" if s is None else f"{s:.0f} s" if s < 100 else f"{s / 60:.1f} min" if s < 6000 else f"{s / 3600:.1f} h"

if __name__ == "__main__":
    print(f"one by one: {one:,.0f} events/s, a hundred at a time: {many:,.0f}/s\n")
    print("evening        events/s   waiting after 2 h      one by one   limit 2,000/s   100 at a time")
    for name, rate in (("ordinary", EVENING), ("Black Friday", PEAK)):
        n = rate * AWAY
        print(f"{name:12} {rate:10} {n:12,} = {n * BYTES / 1e9:.1f} GB {words(catch_up(n, rate, one)):>13} {words(catch_up(n, rate, GENTLE)):>15} {words(catch_up(n, rate, many)):>15}")
    assert EVENING * AWAY == 864_000 and 7_300 < catch_up(864_000, 120, one) < 8_100
