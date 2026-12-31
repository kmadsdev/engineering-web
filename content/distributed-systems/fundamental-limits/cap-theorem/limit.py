# What one card may take without the bank being asked. $200 a day, from the eleventh day $500. Run: python3 limit.py
def allowed(days):
    return 200 * min(days, 10) + 500 * max(0, days - 10)


if __name__ == "__main__":
    print("days without the line  limit per day, added up  the same as one limit per cut")
    for days in (1, 7, 10, 20, 30, 42, 50):
        print(f"{days:21}  ${allowed(days):22,}  $200")
    assert allowed(42) == 10 * 200 + 32 * 500 == 18_000
