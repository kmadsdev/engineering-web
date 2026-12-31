# Step 4: whom does Cem bar? Run: python3 step4.py                 one rule alone: python3 step4.py slip
import sys
import step2
from step1 import *

TRUSTED = {"203.0.113.7"}                           # helpers that Cem knows. Dina is one

RULES = {   # peer = the address that Cem sees himself, slip = the addresses written in X-Forwarded-For
    "peer":  lambda peer, slip: peer,                                       # whoever stands in front of me
    "slip":  lambda peer, slip: slip[0] or peer,                            # what the slip says, whoever brings it
    "trust": lambda peer, slip: (slip[-1] or "no slip") if peer in TRUSTED else peer,
}

def market(rule):
    barred = set()
    class Strict(step2.Cem):
        def do_GET(self):
            customer = rule(self.address(), [a.strip() for a in self.listed("X-Forwarded-For").split(",")])
            if customer in barred:
                return self.say(403, "Cem: not you again")
            if self.path.endswith("coin=false"):
                barred.add(customer)
                return self.say(403, "Cem: this coin is false")
            super().do_GET()
    return listen(Strict)

def rollo(door, path, slip=""):                     # he goes to the hall himself, and may bring a slip
    return ask("Rollo", "Cem", door, f"GET {path} HTTP/1.1\r\nHost: www.market.example\r\n{slip}\r\n".encode()).decode()

def try_out(rule, who):
    door = INTERNET["www.market.example:80"] = market(RULES[rule])
    dina = listen(Dina)
    if who == "Brandt":
        order("Brandt", "/apples?coin=false", dina)
    else:                                           # the Lunds' address on Rollo's own slip
        rollo(door, "/apples?coin=false", f"X-Forwarded-For: {ADDRESS['Lund']}\r\n")
    served = {f: " 200 " in order(f, "/apples", dina) for f in ("Lund", "Brandt", "Okafor")}
    return {**served, "Rollo": " 200 " in rollo(door, "/apples")}

if __name__ == "__main__":
    step2.SELLS["/apples"], step2.PORT["stall 31"] = ["stall 31"], listen(Stall)
    print(f"{'rule':5}  {'false coin from':15}  " + "  ".join(f"{n:6}" for n in ("Lund", "Brandt", "Okafor", "Rollo")).rstrip())
    for rule in sys.argv[1:] or RULES:
        if rule not in RULES:
            sys.exit("rules: " + ", ".join(RULES))
        for who in ("Brandt", "Rollo"):
            served = try_out(rule, who)
            print(f"{rule:5}  {who:15}  " + "  ".join("apples" if ok else "BARRED" for ok in served.values()))
            if rule == "trust":
                assert [n for n, ok in served.items() if not ok] == [who]
