# ex4.py: giving a lease back early. By name, or by the number of the lease?
from step1 import Giver


class ByName(Giver):
    def release(self, who, number=None):
        if self.holder == who:
            self.holder = None
            return "released"
        return "not yours"


class ByNumber(Giver):
    number = 0

    def ask(self, who, length, now, renews=None):
        alive = self.holder == who and now < self.end
        if renews is not None and (renews != self.number or not alive):
            return None                           # what has ended can't be renewed
        answer = super().ask(who, length, now)
        if answer is not None and renews is None:
            self.number += 1                      # a new lease, not a longer old one
        return answer

    def release(self, who, number):
        if (self.holder, self.number) == (who, number):
            self.holder = None
            return "released"
        return "not yours"


for kind in (ByName, ByNumber):
    giver = kind()
    giver.ask("S1", 10, 0)                        # lease 1
    giver.ask("S1", 10, 11)                       # lease 2, after the first has ended
    late = giver.release("S1", 1)                 # the release of lease 1 arrives only now
    s2 = giver.ask("S2", 10, 12)
    print(f"{kind.__name__:<9} late release: {late:<10} S2 asks: {'yes  <- TWO HOLDERS' if s2 else 'no'}")

giver = ByNumber()
giver.ask("S1", 10, 0)
print("renewal at  5 s:", giver.ask("S1", 10, 5, renews=1), " number", giver.number)
print("renewal at 50 s:", giver.ask("S1", 10, 50, renews=1), " the lease had ended")
print("new one at 50 s:", giver.ask("S1", 10, 50), " number", giver.number, "-> read the data again")
giver.release("S1", 2)
print("renewal after the release:", giver.ask("S1", 10, 51, renews=2))
