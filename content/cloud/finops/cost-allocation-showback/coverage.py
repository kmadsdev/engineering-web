# Share of Marola's bill that has an owner, month by month. Run: python3 coverage.py
# Set: 50.0 % is found by account, 6.1 % (support) can never carry a tag, 10 % of the rest is replaced each month.
ACCOUNT, NEVER, NEW = 50.0, 6.1, 0.10
def course(repair=None, months=12):
    left, out = 100 - ACCOUNT - NEVER, []
    for m in range(months + 1):
        if m: left *= 1 - NEW                          # what's new must have a tag, or it isn't created
        if m == repair: left /= 2                      # people name owners for the most expensive half
        out.append(100 - NEVER - left)
    return out
RULE, REPAIR = course(), course(repair=3)
assert abs(RULE[9] - (93.9 - 43.9 * 0.9 ** 9)) < 1e-9  # by hand: 76.9 %
if __name__ == "__main__":
    print("month   rule for new things   and half repaired in month 3")
    for m in (0, 1, 2, 3, 6, 9, 12): print(f"{m:5}{RULE[m]:20.1f} %{REPAIR[m]:20.1f} %")
