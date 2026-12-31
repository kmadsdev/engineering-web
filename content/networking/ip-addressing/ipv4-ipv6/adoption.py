# How many of Google's users come over IPv6? Reads google-ipv6.tsv.
# Run: python3 adoption.py
import os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [line.split() for line in open(os.path.join(HERE, "google-ipv6.tsv")) if line[0] != "#"]
years = {int(a): float(b) for a, b in rows if len(a) == 4}
days = {datetime.date(*map(int, a.split("-"))): float(b) for a, b in rows if len(a) > 4}
mean = lambda values: sum(values) / len(values)
weekend = mean([v for d, v in days.items() if d.weekday() >= 5])
week = mean([v for d, v in days.items() if d.weekday() < 5])

if __name__ == "__main__":
    print("mean of the year: " + ", ".join("%d %.1f %%" % (y, years[y]) for y in (2012, 2015, 2018, 2021, 2024, 2026)))
    print("%s to %s: %.1f %% on weekdays, %.1f %% on Saturdays and Sundays" % (min(days), max(days), week, weekend))
    print("growth per year: %.1f points from 2015 to 2020, %.1f from 2021 to 2026" % (
        (years[2020] - years[2015]) / 5, (years[2026] - years[2021]) / 5))
