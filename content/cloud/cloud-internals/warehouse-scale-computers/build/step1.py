"""Step 1: a building with 56,000 servers. When does the next one crash?"""
import random

SERVERS, YEARLY = 56_000, 0.05              # 5 of 100 servers crash in a year
HOURS = 365 * 24


def crashes(rng, servers=SERVERS, yearly=YEARLY):
    """The hours of one year at which some server crashes."""
    hour, found = 0.0, []
    while True:
        hour += rng.expovariate(servers * yearly / HOURS)      # time until the next crash
        if hour > HOURS:
            return found
        found.append(hour)


if __name__ == "__main__":
    year = crashes(random.Random(1))
    print("day 1:", "  ".join(f"{int(h):02d}:{int(h % 1 * 60):02d}" for h in year if h < 24))
    per_day = [0] * 365
    for h in year:
        per_day[int(h // 24)] += 1
    print(f"one year: {len(year):,} crashes, {len(year) / 365:.1f} a day, worst day {max(per_day)}")
    print(f"days without a crash: {per_day.count(0)}")
    print(f"one server alone: a crash every {1 / YEARLY:.0f} years")
