"""Step 5: the cooling stops. How long does the building have, and what saves it?"""
import sys

IT = 28.0                                    # MW of heat from the servers
AIR, STEEL, WATER = 30, 700, 419             # MJ that warm each of them by one degree
START, LIMIT, LOCK = 25.0, 40.0, 33.0        # degrees: normal, servers at risk, chillers refuse
CHILLER = 7.0                                # MW that one chiller carries away, 4 are needed


def run(first, shed_at=None, keep=1.0, every=1.0, show=False):
    """Minute by minute. One of 5 chillers is restarted `every` minutes from `first` on."""
    temp, on, course, off, shed = START, 0, [], None, False
    for tenth in range(600):                 # steps of 6 seconds, one hour in all
        minute = tenth / 10
        if minute >= first + on * every and on < 5 and temp < LOCK:
            on += 1
        shed = shed or (shed_at is not None and temp >= shed_at)     # they stay off
        heat = IT * (keep if shed else 1.0)
        if off is None and temp >= LIMIT:
            off = minute                     # emergency: everything is switched off
        if off is not None:
            heat = 0.0
        temp += (heat - on * CHILLER) * 6 / (AIR + STEEL + WATER)
        temp = max(temp, START)
        course.append((minute, temp, on))
    return off, max(t for _, t, _ in course), course


if __name__ == "__main__":
    print("chillers from  servers shed at      hottest   all off after")
    for first, shed, keep in ((99, None, 1), (3, None, 1), (6, None, 1), (6, 28, 0.4), (99, 28, 0.4)):
        off, top, _ = run(first, shed, keep)
        print(f"{'never' if first == 99 else 'minute ' + str(first):<15}"
              f"{'never' if shed is None else f'{shed} degrees, {1 - keep:.0%}':<20}"
              f"{top:>5.1f} °C   {'-' if off is None else f'{off:.1f} min'}")
