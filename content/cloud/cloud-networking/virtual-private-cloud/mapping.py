# A mapping service, 1,900 hosts with caches, and an address that moves. Run: python3 mapping.py, or: python3 mapping.py curve
import heapq, math, random, sys
random.seed(13)
VNI, DB, HOSTS, RATE, RTT = 5140, "10.40.96.15", 1900, 20, 0.0006     # packets/s per host, seconds
WRONG = []                                                                # times of all packets that went to the old host
class Host:
    def __init__(self, name): self.name, self.local, self.cache, self.forward = name, set(), {}, {}
    def receive(self, vni, dst):                       # the check on arrival
        if (vni, dst) in self.local: return "delivered"
        return "forwarded" if (vni, dst) in self.forward else "dropped"

def run(repair, forwards, ttl=30):
    truth = {(VNI, DB): "H2"}                          # the mapping service
    hosts = {h: Host(h) for h in ("H2", "H7")}
    hosts["H2"].local.add((VNI, DB))
    senders = [Host(f"S{i}") for i in range(HOSTS)]
    for s in senders: s.cache[VNI, DB] = truth[VNI, DB]
    hosts["H2"].local.clear(); hosts["H7"].local.add((VNI, DB)); truth[VNI, DB] = "H7"     # t = 0: the move
    if forwards: hosts["H2"].forward[VNI, DB] = "H7"
    fixed, count, last, events = {}, {"delivered": 0, "forwarded": 0, "dropped": 0}, 0, []
    for i in range(HOSTS):                             # when does each sender learn the new place?
        if repair == "expiry": fixed[i] = random.uniform(0, ttl)
        if repair == "push": fixed[i] = random.lognormvariate(math.log(0.184), 0.4906)
        heapq.heappush(events, (random.expovariate(RATE), i))
    while events:
        t, i = heapq.heappop(events)
        if t >= fixed.get(i, 1e9): senders[i].cache[VNI, DB] = truth[VNI, DB]
        there = senders[i].cache[VNI, DB]
        result = hosts[there].receive(VNI, DB); count[result] += 1
        if there == "H2":
            last = t; WRONG.append(t)
            if repair == "redirect": fixed.setdefault(i, t + RTT)
        if t < 60 and there == "H2": heapq.heappush(events, (t + random.expovariate(RATE), i))
    return count, last

h7 = Host("H7"); h7.local.add((VNI, DB))                                    # H7 runs the database of 5140
print("same address from network 5140:", h7.receive(VNI, DB), "| from network 9001:", h7.receive(9001, DB))
print(f"{'repair':30}{'to the wrong host':>18}{'lost':>9}{'expected':>10}{'last one after':>16}")
mean = 0.184 * math.exp(0.4906**2 / 2)
for name, repair, fwd, expect in (("expiry after 30 s", "expiry", 0, HOSTS * RATE * 15), ("push", "push", 0, HOSTS * RATE * mean),
        ("redirect by the old host", "redirect", 1, HOSTS * (1 + RATE * RTT)), ("push, old host forwards", "push", 1, HOSTS * RATE * mean)):
    WRONG.clear(); c, last = run(repair, fwd)
    if "curve" in sys.argv:                                               # packets per second to the old host, per 50 ms
        print(name + ":", *(20 * sum(k / 20 <= t < (k + 1) / 20 for t in WRONG) for k in range(20))); continue
    print(f"{name:30}{c['dropped'] + c['forwarded']:18,}{c['dropped']:9,}{expect:10,.0f}{last:14.2f} s")
