# Break it: only one coin of 4 is left in the till, and the notebook forgets to write that down. python3 forgot.py
CANNOT = float("inf")

def fewest(amount, fours, coins, notebook, forget):
    if amount == 0:
        return 0
    question = amount if forget else (amount, fours)    # what the answer is written under
    if question not in notebook:
        best = CANNOT
        for last in coins:
            if last <= amount and (last != 4 or fours > 0):
                best = min(best, 1 + fewest(amount - last, fours - (last == 4), coins, notebook, forget))
        notebook[question] = best
    return notebook[question]

if __name__ == "__main__":
    print("amount  right  forgot, tries 1 first  forgot, tries 6 first")
    wrong = [0, 0]
    for amount in range(31):
        right = fewest(amount, 1, (1, 4, 6), {}, False)
        small, large = (fewest(amount, 1, coins, {}, True) for coins in ((1, 4, 6), (6, 4, 1)))
        wrong = [wrong[0] + (small != right), wrong[1] + (large != right)]
        if amount in (4, 7, 8, 12, 14, 16):
            print(f"{amount:6}  {right:5}  {small:21}  {large:21}")
    print("wrong among 0 to 30:", *wrong)
