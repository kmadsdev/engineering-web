# Step 5: a leader. It can compare and set, and it can be yesterday's leader without knowing it.
from step2 import Op, check
from step4 import Careful


class Server:
    def __init__(self):
        self.term, self.version, self.value, self.leads = 4, 1, "open", False


class Cluster:
    """Three servers, numbers 0 to 2. No clock: whoever can be reached answers at once."""
    def __init__(self, leader=0):
        self.servers, self.alone = [Server() for _ in range(3)], None     # alone: is cut off
        self.servers[leader].leads = True

    def reach(self, a):
        return [s for b, s in enumerate(self.servers) if b == a or self.alone not in (a, b)]

    def elect(self, n):
        me, group = self.servers[n], self.reach(n)
        term = max(s.term for s in group) + 1
        votes = [s for s in group if s.version <= me.version]    # nobody votes for older data
        if len(votes) >= 2:
            for s in group:
                s.term, s.leads = term, s is me

    def confirm(self, n):
        """Do two of three still accept server n as their leader?"""
        me, group = self.servers[n], self.reach(n)
        if any(s.term > me.term for s in group):
            me.leads = False                                     # it learns that its time is over
        return me.leads and len(group) >= 2

    def cas(self, n, old, new):
        me = self.servers[n]
        if not self.confirm(n):
            return None                                          # no answer
        if me.value != old:
            return False
        for s in self.reach(n):
            s.term, s.version, s.value = me.term, me.version + 1, new
        return True

    def read(self, n, ask_first):
        if ask_first and not self.confirm(n):
            return None
        return self.servers[n].value


def valley(ask_first):
    c = Cluster(leader=0)
    c.alone = 0                                                  # 0 ms: server 1 is cut off
    c.elect(2)                                                   # 160 ms: server 3 leads term 5
    history = []
    if c.cas(2, "open", "closed"):
        history.append(Op("Selma", 170, 171.5, "cas", ("open", "closed")))
    answer = c.read(0, ask_first)                                # Yann asks server 1
    if answer:
        history.append(Op("Yann", 180, 180.6, "read", answer))
    print(f"  Yann hears: {answer or 'no answer'}.", "One order fits." if check(history)[0] else "NO ORDER FITS.")
    c.alone = None                                               # the cut is over
    assert c.read(0, ask_first=True) is None and c.read(2, ask_first=True) == "closed"


def vest_on_copies():
    """Look, and if the vest is free, write your name. Built from the reads and writes of step 4."""
    signs = Careful(lambda who, i, back: 0.3)
    signs.copies = [(1, "", "free")] * 3

    def take(who):
        newest = max((yield ("ask",)))
        yield ("store", newest)
        if newest[2] == "free":
            yield ("store", (newest[0] + 1, who, who))
            signs.done(who, 0.0, "cas", ("free", who))
    signs.start(0.0, "Livia", take("Livia"))
    signs.start(0.1, "Marek", take("Marek"))
    return signs.run()


if __name__ == "__main__":
    print("The leader answers from memory:")
    valley(ask_first=False)
    print("The leader asks first whether it still leads:")
    valley(ask_first=True)
    print("One vest, taken with a look and then a write:")
    history = vest_on_copies()
    print("  it belongs to", " and ".join(op.who for op in history) + ".",
          "One order fits." if check(history, "free")[0] else "NO ORDER FITS.")
    c = Cluster()
    c.cas(0, "open", "free")
    print("One vest, taken with compare-and-set:")
    print("  Livia:", c.cas(0, "free", "Livia"), " Marek:", c.cas(0, "free", "Marek"))
