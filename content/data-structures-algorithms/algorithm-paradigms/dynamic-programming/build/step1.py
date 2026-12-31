# How few coins make one amount? Ask for every coin that could be the last one. python3 step1.py
COINS = (1, 4, 6)
CANNOT = float("inf")                   # "infinity": this amount can't be paid

def fewest(amount):
    if amount == 0:
        return 0
    return min((1 + fewest(amount - last) for last in COINS if last <= amount), default=CANNOT)

if __name__ == "__main__":
    for amount in (4, 7, 8, 12):
        print(f"{amount:3} needs {fewest(amount)} coins")
