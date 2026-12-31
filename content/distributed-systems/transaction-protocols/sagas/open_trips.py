# How many trips are open: on a calm day, with a few slow ones, and while the flight service is down. Run: python3 open_trips.py
RATE = 1000 / 3600                                    # trips per second
def average_seconds():
    hotel, card, flight = 1 / 200, 1 / 100, 1 / 50
    return (hotel * 0.3 + (1 - hotel) * card * (0.6 + 0.1) + (1 - hotel) * (1 - card) * flight * (0.9 + 0.2)
            + (1 - hotel) * (1 - card) * (1 - flight) * 1.2)

def back_again(first_try, down=600):
    """The first try after the outage. Waits of 1, 2, 4 ... 64, then 100 s, as Temporal does it by default."""
    t, wait = first_try, 1
    while t < down:
        t, wait = t + wait, min(2 * wait, 100)
    return t

def course(down=600, until=780, every=5):
    """Trips that wait for the flight service, every 5 s. It's down from 0 to 600."""
    tries = [(n / RATE, back_again(n / RATE, down)) for n in range(int(down * RATE) + 1)]
    return [(t, sum(1 for a, b in tries if a <= t < b)) for t in range(0, until + 1, every)]

if __name__ == "__main__":
    mean = average_seconds()
    print(f"average trip              {mean:.2f} s, open at any moment {RATE * mean:.2f}")
    stuck = 1000 * 0.995 * 0.99 * 0.02 / 500           # refunds an hour that never work
    print(f"stuck refunds             {stuck:.2f} an hour, each waits 8 h: {stuck * 8:.2f} more open trips")
    curve = course()
    peak = max(n for _, n in curve)
    print(f"flight service down 600 s peak {peak} open, {peak * 480:,}.00 charged without a ticket")
    last = max(t for t, n in curve if n > 0)
    print(f"after the outage          {dict(curve)[620]} still wait after 20 s, {dict(curve)[660]} after 60 s, none after {last + 5 - 600} s")
    print(f"longest wait              {max(back_again(n / RATE) - n / RATE for n in range(int(600 * RATE) + 1)):.0f} s")
    late = [n / RATE for n in range(int(600 * RATE) + 1) if n / RATE <= 600 - 30]
    print(f"turn around after 30 s    peak {round(30 * RATE)} open, {len(late)} turned around for {len(late) * 27.45:,.2f}")
    tries, t, wait = 1, 0, 1
    while t + wait <= 3600:
        t, wait, tries = t + wait, min(2 * wait, 100), tries + 1
    print(f"one stuck call            {tries} tries in the first hour")
    assert abs(600 * RATE - 166.7) < 0.1 and tries == 1 + 7 + (3600 - 127) // 100
