"""How late the news comes after an outage. Run: python3 schedule.py"""
from statistics import median
PAUSES = [5, 5 * 60, 30 * 60, 2 * 3600, 5 * 3600, 10 * 3600, 14 * 3600, 20 * 3600, 24 * 3600]   # the example of Standard Webhooks
AT = [0]
for pause in PAUSES: AT.append(AT[-1] + pause)

def hms(s): return f"{int(s) // 3600}:{int(s) // 60 % 60:02}:{int(s) % 60:02}"
def late(age):
    """The shop opens when the news is `age` seconds old. How long until the next attempt? None: there is none."""
    return next((t - age for t in AT if t >= age), None)

def outage(hours):
    """All news of an outage, one per second: how long after the reopening does each arrive?"""
    return sorted(late(age) for age in range(1, int(hours * 3600) + 1))

if __name__ == "__main__":
    print("attempt  after")
    for n, t in enumerate(AT, 1): print(f"{n:7}  {hms(t):>8}")
    assert hms(AT[-1]) == "75:35:05"
    print("\nOutage of   the oldest news comes   half of all have come   90 of 100 have come")
    for h in (0.25, 1, 6, 24):
        x = outage(h)
        print(f"{h:5} h     {hms(late(h * 3600)):>8} later        {hms(median(x)):>8} later          {hms(x[int(len(x) * 0.9)]):>8} later")
    assert late(6 * 3600) == 7 * 3600 + 35 * 60 + 5 - 6 * 3600 == 5705
