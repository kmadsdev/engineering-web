# Step 6: test it. Random cuts, and two promises that have to hold in every run.
import random
from step3 import Server, cluster


class Watched(Server):
    def lead(self):
        self.net.leaders.setdefault(self.term, set()).add(self.name)
        super().lead()

    def learn(self, index):
        super().learn(index)
        for i in range(81, self.commit + 1):          # every server must agree, for ever
            mine = self.log[i] if i < len(self.log) else None
            if self.net.promised.setdefault(i, mine) != mine:
                raise AssertionError("two servers applied different entries")


def run(seed):
    net, servers = cluster(seed=seed, quiet=True, kind=Watched)
    net.leaders, net.promised, net.broken_promise = {}, {}, False
    rng = random.Random(seed)
    try:
        for round in range(30):
            net.heal()
            for name in rng.sample(list(net.servers), 2):          # two servers lose links
                net.cut(name, *rng.sample(list(net.servers), 4))
            for s in servers:
                if s.role == "leader":
                    s.propose(f"ana -{round}")
            net.run((round + 1) * 200)
        net.heal()
        net.run(8000)
    except AssertionError:                            # from here, or from on_append in step 3
        net.broken_promise = True
    twice = any(len(names) > 1 for names in net.leaders.values())
    return len(net.promised), len(net.leaders), twice, net.broken_promise


for rule in (True, False):
    Server.CHECK_LOG = rule
    results = [run(seed) for seed in range(300)]
    print(f"up-to-date rule {'on ' if rule else 'off'}: {sum(r[0] for r in results):,} entries, "
          f"{sum(r[1] for r in results):,} leaders, two leaders in a term: {sum(r[2] for r in results)} runs, "
          f"a confirmed entry changed: {sum(r[3] for r in results)} of 300 runs")
