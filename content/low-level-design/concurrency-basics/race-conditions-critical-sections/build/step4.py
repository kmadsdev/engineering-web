# Five cures in every order. Run: python3 step4.py
from step1 import Bank
from step3 import explore, honest, now_has

def free(bank): return lambda: getattr(bank, "line", None) is None

def take_off(bank, me):                      # "take off 80": a safe step, but the check is an older one
    yield "asks how much there is"
    if bank.card >= 80:
        yield "says: take off 80"
        bank.card -= 80; bank.till[me] = 80

def looks_again(bank, me):
    yield "asks how much there is"
    if bank.card >= 80:
        yield "asks once more"
        seen = bank.card
        if seen >= 80:
            yield "says: now it has 20"
            bank.card = seen - 80; bank.till[me] = 80

def line_for_the_act(bank, me):              # the lock is there, but the look is outside
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "gets the line", free(bank)
        bank.line = me
        yield "says: now it has 20"
        bank.card = seen - 80; bank.till[me] = 80
        yield "hangs up"
        bank.line = None

def one_sentence(bank, me):
    yield "says: 80, if there are 80"
    if bank.card >= 80: bank.card -= 80; bank.till[me] = 80

def stays_on_the_line(bank, me):
    yield "gets the line", free(bank)
    bank.line = me
    yield "asks how much there is"
    seen = bank.card
    if seen >= 80:
        yield "says: now it has 20"
        bank.card = seen - 80; bank.till[me] = 80
    yield "hangs up"
    bank.line = None

if __name__ == "__main__":
    for teller in (now_has, take_off, looks_again, line_for_the_act, one_sentence, stays_on_the_line):
        found = explore([teller, teller], Bank, honest)
        assert (len(found["bad"]) == 0) == (teller in (one_sentence, stays_on_the_line)) and not found["stuck"]
        print(f"{teller.__name__:18}{found['orders']:4} orders, {len(found['bad']):3} bad")
