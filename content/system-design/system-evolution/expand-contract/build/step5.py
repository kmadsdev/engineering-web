# Step 5: who still uses the old form? 40 callers, one of them comes every 28 days.   python3 step5.py days | wait
import math, random, sys
EVERY = 28

def callers(first_visit=23):                                    # caller -> the days on which it uses the old form
    dice = random.Random(3)
    days = {f"garden {n}": range(0, dice.randint(1, 21)) for n in range(1, 40)}     # each day until its new key is there
    days["bins"] = range(first_visit, 400, EVERY)
    return days

def drop_day(days, silence):                                    # the first day after so many days without any use
    quiet = 0
    for day in range(400):
        used = [who for who, when in days.items() if day in when]
        if used == ["bins"]: days["bins"] = range(day, day + 1) # found: from now on it has the new key
        quiet = 0 if used else quiet + 1
        if quiet == silence: return day

def missed(silence):                                            # in how many of the 28 possible rhythms is the bin man locked out?
    count = 0
    for first in range(21, 21 + EVERY):
        days = callers(first)
        count += drop_day(days, silence) < first
    return count

if __name__ == "__main__" and sys.argv[1] == "days":
    days = callers()
    for day in (0, 5, 10, 15, 18, 20, 21, 22, 23, 24, 51):
        used = [who for who, when in days.items() if day in when]
        print(f"day {day:2}: {len(used):2} use the old form  {'#' * len(used)}{'  <- ' + used[0] if len(used) == 1 else ''}")
    print("silent for 35 days on day", drop_day(callers(), 35))
    assert drop_day(callers(), 35) == 23 + 35
elif __name__ == "__main__":
    print("the old lock was silent for   locked out, monthly   locked out, now and then")
    for silence in (1, 7, 14, 21, 28, 35, 56, 84):
        print(f"{silence:12} days{missed(silence):18} of {EVERY}{100 * math.exp(-silence / EVERY):22.0f} %")
