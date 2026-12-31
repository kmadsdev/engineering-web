# Step 3: try to break it. A run is a list of calls in any order. Lost calls, late calls, restarts. Run: python3 step3.py
import random
from step1 import Acceptor, pick


class Group:
    """Five acceptors, and callers with numbers 1 to 6. Odd numbers want T1, even ones T2."""
    Voter = Acceptor
    pick = staticmethod(pick)

    def __init__(self, size=5):
        self.voters = [self.Voter(f"S{i + 1}") for i in range(size)]
        self.need = size // 2 + 1
        self.promises, self.value, self.votes = {}, {}, {}

    def ask(self, n, i, lost=False):             # first call. If the answer is lost, only the acceptor knows of it
        reply = self.voters[i].prepare(n)
        if reply[0] == "promise" and not lost:
            self.promises.setdefault(n, {})[i] = reply

    def tell(self, n, i):                        # second call. The value is fixed once, with the first of them
        if n not in self.value:
            self.value[n] = self.pick(self.promises[n].values(), "T1" if n % 2 else "T2")
        if self.voters[i].accept(n, self.value[n])[0] == "accepted":
            self.votes.setdefault(n, set()).add(i)

    def restart(self, i):                        # the disk is still there, so nothing is lost
        pass

    def chosen(self):                            # seen from above. No server knows this
        return {self.value[n] for n, who in self.votes.items() if len(who) >= self.need}


def random_run(group, rng, calls=60):
    story = []
    for _ in range(calls):
        n, i = rng.randint(1, 6), rng.randrange(len(group.voters))
        if rng.random() < 0.05:
            step = ("restart", i)
        elif len(group.promises.get(n, [])) >= group.need and rng.random() < 0.8:
            step = ("tell", n, i)
        else:
            step = ("ask", n, i, rng.random() < 0.1)
        getattr(group, step[0])(*step[1:])
        story.append(step)
        if step[0] == "tell" and len(group.chosen()) > 1:
            break
    return story


def test(kind, runs, seed=32):
    rng, decided, broken = random.Random(seed), 0, 0
    for _ in range(runs):
        group = kind()
        random_run(group, rng)
        decided += len(group.chosen()) == 1
        broken += len(group.chosen()) > 1
    return decided, broken


if __name__ == "__main__":
    decided, broken = test(Group, 10_000)
    print(f"10,000 random runs: {decided:,} decided, {10_000 - decided - broken:,} undecided, {broken} with two values")
    assert broken == 0
