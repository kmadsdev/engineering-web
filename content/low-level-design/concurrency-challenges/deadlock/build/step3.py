# Two cures with real threads. Run: python3 step3.py
import random, time
from step1 import Account, give, move, run, take

def by_number(me, source, target, amount, pause):
    first, second = sorted((source, target), key=lambda account: account.number)
    take(me, first)
    pause()
    take(me, second)
    source.balance -= amount
    target.balance += amount
    give(second)
    give(first)

def give_way(me, source, target, amount, pause):
    longest = 0.0001
    while True:
        take(me, source)
        pause()
        if target.lock.acquire(blocking=False): break           # take it if it's free, never wait for it
        give(source)
        time.sleep(random.uniform(0, longest))                  # a pause of random length, and longer each time
        longest = min(2 * longest, 0.01)
    target.owner = me
    source.balance -= amount
    target.balance += amount
    give(target)
    give(source)

def busy_day(cure, threads=8, transfers=150, accounts=5):
    bank = [Account(number, 100) for number in range(accounts)]
    def work(me):
        for _ in range(transfers):
            source, target = random.sample(bank, 2)
            cure(me, source, target, 1, lambda: time.sleep(0.00001))
    stuck = run({f"thread {n}": work for n in range(threads)}, limit=2 if cure is move else 30)
    return len(stuck), sum(account.balance for account in bank)

if __name__ == "__main__":
    for cure in (move, by_number, give_way):
        stuck, total = busy_day(cure)
        print(f"{cure.__name__:10} {stuck} of 8 threads hang, {total} in the bank")
