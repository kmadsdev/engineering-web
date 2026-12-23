# Exercise 3: "five wrong passwords, then wait", counted in 24 heads. Run: python3 answer3.py
def tries(waiters, shared):
    counters, allowed = [0] * waiters, 0
    for n in range(1000):                       # the attacker's tries, one waiter after the other
        mine = 0 if shared else n % waiters
        if counters[mine] < 5: counters[mine] += 1; allowed += 1
    return allowed

print("a counter in each of 24 heads:", tries(24, False), "tries before everybody says no")
print("one counter on the board:     ", tries(24, True))
