# Exercise 2: 80 move from account 7 to account 8 while somebody adds up both. Run: python3 ex2.py
from step3 import explore

class Bank:
    def __init__(self): self.a7, self.a8, self.sum, self.lines, self.card, self.till = 100, 100, None, {}, 0, [0]

def get(bank, me, account):                  # wait for the line of this account, then take it
    return f"gets the line of {account}", lambda: account not in bank.lines

def transfer(first=None, second=None):
    def run(bank, me):
        for account in filter(None, (first, second)):
            yield get(bank, me, account); bank.lines[account] = me
        yield "takes 80 from account 7"; bank.a7 -= 80
        yield "puts 80 on account 8"; bank.a8 += 80
        if first: yield "hangs up both"; bank.lines.clear()
    return run

def audit(first=None, second=None):
    def run(bank, me):
        for account in filter(None, (first, second)):
            yield get(bank, me, account); bank.lines[account] = me
        yield "reads account 7"; seven = bank.a7
        yield "reads account 8"; bank.sum = seven + bank.a8; sums.add(bank.sum)
        if first: yield "hangs up both"; bank.lines.clear()
    return run

for name, crew in (("no common lock", [transfer(), audit()]),
                   ("both take 7, then 8", [transfer(7, 8), audit(7, 8)]),
                   ("one takes 8 first", [transfer(7, 8), audit(8, 7)])):
    sums = set()
    found = explore(crew, Bank, lambda bank: bank.sum == 200)
    print(f"{name:21}{found['orders']} orders, {len(found['bad'])} bad, {len(found['stuck'])} stuck, sums seen: {sorted(sums)}")
