"""Step 5: who may call whom. The rule belongs to the desk and is checked where it sits."""
from step1 import BAKERY, LAWYERS, BOOK
from step2 import building
from step4 import HelpfulHost, move

RULES = {(BAKERY, "10.40.96.15"): {"10.40.12.7"}}   # only the checkout may call the orders database

class GuardedHost(HelpfulHost):
    def deliver(self, network, src, dst, words):
        allowed = RULES.get((network, dst), set())  # no rule means: nobody
        if src not in allowed: return f"{self.floor}: rejected silently, {src} may not call {dst}"
        return super().deliver(network, src, dst, words)

if __name__ == "__main__":
    BOOK[BAKERY, "10.40.12.8"] = "floor 2"          # a second machine of the bakery, not in the rule
    h = building(GuardedHost)
    h["floor 2"].desks[BAKERY, "10.40.12.8"] = "the website"
    for src in ("10.40.12.7", "10.40.12.8"):
        print(h["floor 2"].send(BAKERY, src, "10.40.96.15", "flour?"))
    move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful=True)
    for src in ("10.40.12.7", "10.40.12.8"):        # the rule moves with her
        print(h["floor 2"].send(BAKERY, src, "10.40.96.15", "sugar?"))
