# Two tellers and one card. Run: python3 step1.py        and then: python3 step1.py pause
import sys, threading, time

class Bank:
    def __init__(self):
        self.card = 100                      # what Volker's card says about account 7
        self.till = [0, 0]                   # what each teller has paid out

def teller(bank, me, pause):
    seen = bank.card                         # "How much is on number 7?"
    if seen >= 80:
        pause()                              # counts the money
        bank.card = seen - 80                # "Number 7 now has 20."
        bank.till[me] = 80

def one_round(pause):
    bank = Bank()
    tellers = [threading.Thread(target=teller, args=(bank, me, pause)) for me in (0, 1)]
    for t in tellers: t.start()
    for t in tellers: t.join()
    return bank

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["pause"]): sys.exit("say nothing, or pause")
    pause = (lambda: time.sleep(0.001)) if sys.argv[1:] else (lambda: None)
    rounds = 1000 if sys.argv[1:] else 20000
    wrong = [bank for bank in (one_round(pause) for _ in range(rounds)) if sum(bank.till) > 80]
    print(f"both paid in {len(wrong)} of {rounds} rounds")
    if wrong: print(f"in the first of them: {sum(wrong[0].till)} paid out, and the card says {wrong[0].card}")
