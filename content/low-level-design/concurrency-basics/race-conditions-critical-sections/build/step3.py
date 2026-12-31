# Tries every order in which the steps of the tellers can follow each other. Run: python3 step3.py
from math import factorial
from step1 import Bank

NAMES = ["Yannis", "Aylin", "Third"]

def now_has(bank, me):                       # each yield announces a step, and others may go first
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "says: now it has 20"
        bank.card = seen - 80
        bank.till[me] = 80

def ready(wish):                             # a wish is a text, or a text and a condition to wait for
    return wish is not None and (isinstance(wish, str) or wish[1]())

def explore(tellers, make, rule):
    result = {"orders": 0, "bad": [], "stuck": []}
    def go(plan):
        bank = make()                        # a new bank, and the plan again from its start
        crew = [t(bank, me) for me, t in enumerate(tellers)]
        wish, story = [next(t) for t in crew], []
        for me in plan:
            text = wish[me] if isinstance(wish[me], str) else wish[me][0]
            wish[me] = next(crew[me], None)  # runs this step, up to the next wish
            story.append(f"{NAMES[me]:7}{text:32}card {bank.card:4}   paid out {sum(bank.till):3}")
        can = [me for me, w in enumerate(wish) if ready(w)]
        for me in can: go(plan + [me])
        if not can:                          # nobody can go on: all are done, or somebody waits for ever
            result["orders"] += 1
            if any(wish): result["stuck"].append(story)
            elif not rule(bank): result["bad"].append(story)
    go([])
    return result

def honest(bank): return bank.card >= 0 and bank.card + sum(bank.till) == 100

if __name__ == "__main__":
    def walker(steps):
        def walk(bank, me):
            for _ in range(steps): yield "a step"
        return walk
    for a in range(1, 5):                    # the explorer against the formula
        for b in range(1, 5):
            seen = explore([walker(a), walker(b)], Bank, lambda bank: True)["orders"]
            assert seen == factorial(a + b) // (factorial(a) * factorial(b))
    print("orders for 4 and 4 steps:", seen)
    found = explore([now_has, now_has], Bank, honest)
    print(f"two tellers: {found['orders']} orders, {len(found['bad'])} of them bad. The first bad one:")
    print("\n".join(found["bad"][0]))
