"""The numbers of Mare's checkout. Run: python3 pool.py            Every sum by hand on the page has an assert here."""
import heapq
RATE, SLOTS, POOL = 46, 40 * 64, 20                 # orders/s, worker slots of `checkout`, connections to the mail server
BUSY = 4600 * 0.062                                 # slots that ordinary requests hold: 4,600/s x 62 ms
FREE = SLOTS - BUSY
CALLS = dict(cpu=20, stock=20, payment=160, receipt=150, mail=40, warehouse=60, loyalty=30, analytics=20)

def fill_time(delay, limit=600):
    """Orders come evenly and take the next free connection. When have the waiting ones used up all free slots?"""
    free_at, leaving, n = [0.0] * POOL, [], 0
    while n / RATE < limit:
        now = n / RATE
        while leaving and leaving[0] <= now: heapq.heappop(leaving)
        done = max(now, heapq.heappop(free_at)) + delay
        heapq.heappush(free_at, done); heapq.heappush(leaving, done); n += 1
        if len(leaving) >= FREE: return now, len(leaving)
    return None, len(leaving)

def refused(delay, seconds=600, dt=0.002):
    """Share of all requests that find no slot in the last minute. Lookers stay 62 ms, orders until their mail is sent."""
    looking, waiting, turned = BUSY, 0.0, 0.0
    for i in range(int(seconds / dt)):
        enter = min(1, max(0, SLOTS - looking - waiting) / (4600 * dt))
        looking += enter * 4600 * dt - looking * dt / 0.062
        waiting += enter * RATE * dt - min(waiting / delay, POOL / delay) * dt
        if i * dt >= seconds - 60: turned += (1 - enter) * dt / 60
    return turned

if __name__ == "__main__":
    print(f"slots {SLOTS}, busy {BUSY:.0f}, free {FREE:.0f}")
    print(f"mail pool full at {POOL / RATE * 1000:.0f} ms, all slots full without a pool at {FREE / RATE:.0f} s")
    print("mail takes   pool sends   pile up      held by mail after 10 min   checkout full after")
    for ms in (40, 200, 400, 430, 440, 500, 800, 2000, 30000):
        d = ms / 1000; t, held = fill_time(d); grow = max(0, RATE - POOL / d)
        print(f"{ms:7,} ms {POOL / d:9.1f}/s {grow:7.1f}/s {'all' if t else held:>18} {f'{t:,.0f} s' if t else 'never':>27}")
        if t: assert abs(t - (FREE - POOL) / grow) / t < 0.05, (ms, t, (FREE - POOL) / grow)
        elif not grow: assert abs(held - RATE * d) <= 1              # Little: arrivals x time
        else: assert abs(held - POOL - grow * 600) <= 2
    for d in (0.8, 30):
        r = refused(d); print(f"{d * 1000:,.0f} ms per mail: later {r * 100:.0f} % of all requests are refused")
        assert abs(r - (1 - POOL / d / RATE)) < 0.01                 # orders get in as fast as mails get out
    before = sum(CALLS.values()); stay = 20 + 20 + 160 + 5
    side = 20 + 20 + 160 + max(CALLS[c] for c in ("receipt", "mail", "warehouse", "loyalty", "analytics"))
    side_real = 20 + 20 + 160 + max(150 + 40, 60, 30, 20)           # the mail carries the PDF, so it comes after it
    print(f"one after the other {before} ms, side by side {side_real} ms, handed over {stay} ms")
    assert (before, side, side_real, stay) == (500, 350, 390, 205)
    print("calls   all answer   failed orders in 30 days of 30 M")
    for n in range(1, 11): print(f"{n:5} {0.999 ** n * 100:11.3f} % {30e6 * (1 - 0.999 ** n):14,.0f}")
    assert round(30e6 * (1 - 0.999 ** 7)) == 209371 and round(30e6 * (1 - 0.999 ** 2)) == 59970
    # ten minutes with a mail server of 800 ms, after the handover: the pile is in a table
    pile, back = (RATE - 25) * 600, 32 / 0.2
    def done(t):                                                     # when is the receipt of second t sent? 46t orders came before it
        end = RATE * t / 25
        return end if end <= 600 else 600 + (RATE * t - 25 * 600) / back
    worst = max(range(601), key=lambda t: done(t) - t)
    print(f"after the handover: {pile:,} receipts wait after 10 minutes, gone {pile / (back - RATE):.0f} s later, "
          f"order of second {worst} waits longest, {done(worst) - worst:.0f} s")
    print(f"everybody with a missing receipt asks once a second: {pile:,} questions/s, every 30 s: {pile / 30:.0f}/s, visitors make 4,600/s")
    per_pod = 4600 / 40 * 8                                          # Kafka's buffer in one pod: 8 events of 1 KB per request
    print(f"32 MB buffer full after {32 * 1024 / per_pod:.0f} s, then 64 slots after {64 / (4600 / 40):.2f} s")
    assert pile == 12600 and worst == 326
