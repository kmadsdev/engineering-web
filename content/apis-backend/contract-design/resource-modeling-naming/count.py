"""What a stranger learns by counting ids. Run: python3 count.py"""
import math, random
from datetime import date

def poisson(mean, dice):                             # how many orders on one day
    limit, k, p = math.exp(-mean), 0, dice.random()
    while p > limit:
        k, p = k + 1, p * dice.random()
    return k

def weeks(dice):
    """A shop sells about 40 orders a day, before a holiday more. A stranger orders a mug every Monday."""
    number, rows = 4117, []
    pace = [40, 40, 42, 45, 60, 75, 35, 40]
    number += 1; before = number                     # the stranger's first order
    for week, mean in enumerate(pace, 1):
        others = sum(poisson(mean, dice) for _ in range(7))
        number += others + 1                         # and the stranger's next one
        rows.append((week, before, number, number - before - 1, others)); before = number
    return rows

def estimate(numbers):                               # highest number seen + the average gap - 1
    return max(numbers) + max(numbers) / len(numbers) - 1

def spread(n, k, dice, tries=20_000):
    got = sorted(estimate(dice.sample(range(1, n + 1), k)) for _ in range(tries))
    return got[tries // 20], sum(got) / tries, got[-tries // 20], (sum((g - n) ** 2 for g in got) / tries) ** .5

GITHUB = {date(2016, 1, 1): 48_865_431, date(2016, 7, 1): 62_349_499, date(2017, 1, 1): 77_759_991, date(2017, 7, 1): 95_931_720,
          date(2018, 1, 1): 115_891_072, date(2018, 7, 1): 139_288_474, date(2019, 1, 1): 163_703_958, date(2019, 7, 1): 194_572_649,
          date(2020, 1, 1): 231_158_392, date(2020, 7, 1): 276_234_721, date(2021, 1, 1): 325_891_400, date(2021, 7, 1): 381_861_907,
          date(2022, 1, 1): 443_443_617, date(2022, 7, 1): 509_267_545, date(2023, 1, 1): 584_019_612, date(2023, 7, 1): 660_820_951,
          date(2024, 1, 1): 737_654_748, date(2024, 7, 1): 822_333_850, date(2025, 1, 1): 910_652_864, date(2025, 7, 1): 1_011_510_996,
          date(2026, 1, 1): 1_126_040_167, date(2026, 7, 1): 1_285_566_602, date(2026, 12, 1): 1_478_590_561}

if __name__ == "__main__":
    dice = random.Random(31)
    print("week   my order   my next one   sold in between")
    for week, a, b, seen, true in weeks(dice):
        assert seen == true
        print(f"{week:>4}   {a:>8}   {b:>11}   {seen:>15}")
    photos = [212, 388, 701, 954, 1310]
    assert round(estimate(photos)) == 1571
    print(f"\n5 numbers seen, the highest is {max(photos)}: estimate {estimate(photos):,.0f}")
    print("numbers seen   9 of 10 estimates lie between   mean    typical error   formula   (true: 1,500)")
    for k in (2, 5, 10, 20, 50):
        low, mean, high, error = spread(1500, k, dice)
        formula = math.sqrt((1500 - k) * 1501 / (k * (k + 2)))
        assert abs(error / formula - 1) < 0.03
        print(f"{k:>12}   {low:>14,.0f} and {high:>5,.0f}   {mean:>11,.0f}   {error:>13,.0f}   {formula:>7,.0f}")
    print("\nGitHub's ids of new repositories, read on 23 December 2026")
    days = [day for day in GITHUB if day.month != 7]
    for a, b in zip(days, days[1:]):
        print(f"{a} to {b}   {GITHUB[b] - GITHUB[a]:>12,} ids   {(GITHUB[b] - GITHUB[a]) / (b - a).days:>10,.0f} a day")
    year = 1_048_112_425 - 850_496_198               # 1 September 2024 to 1 September 2025
    print(f"1 Sep 2024 to 1 Sep 2025: {year:,} ids. GitHub's report says 121 million new repositories: {year / 121e6:.2f} ids for each")
