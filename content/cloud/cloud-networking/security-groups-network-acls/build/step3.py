# Step 3: the gate, a numbered board without memory. Then six packets go past both.
# python3 step3.py          everything right
# python3 step3.py noexit   nobody wrote the line for the way out
import sys
from ipaddress import ip_address, ip_network
from step1 import APPS, CHECKOUT, IN, ORDERS, OUT, Packet
from step2 import SecurityGroup

class NetworkAcl:
    def __init__(self, into, out):
        self.board = {"in": sorted(into), "out": sorted(out)}

    def judge(self, way, p):
        other = p.src if way == "in" else p.dst
        for number, net, low, high, verdict in self.board[way]:     # from the top
            if ip_address(other) in ip_network(net) and low <= p.dport <= high:
                return f"line {number}" if verdict == "allow" else None
        return None                                                 # the last line, *, denies

INTO = [(100, APPS, 5432, 5432, "allow")]
EXIT = [(100, APPS, 32768, 60999, "allow")]

def passes(gate, door, way, p, now):        # inward the gate comes first, outward the door
    order = [("gate", gate.judge(way, p)), ("door", None)] if way == "in" else []
    if way == "out" or order[0][1]:
        order = order[:1] + [("door", door.judge(way, p, now))]
    if way == "out" and order[0][1]:
        order += [("gate", gate.judge(way, p))]
    ok = all(why for _, why in order)
    print(f"{now:>9,} µs  {p.flag:<8}{way:<4}", " | ".join(f"{w}: {why or 'DROP'}" for w, why in order),
          f"| {len(door.notebook)} in notebook")
    return ok

def to_db(flag): return "in", Packet("tcp", CHECKOUT, 41822, ORDERS, 5432, flag)
def to_app(flag): return "out", Packet("tcp", ORDERS, 5432, CHECKOUT, 41822, flag)

if __name__ == "__main__":
    door = SecurityGroup(IN, OUT)
    if "noexit" in sys.argv:
        gate = NetworkAcl(INTO, [])
        for start in (0, 1_000_000, 2_000_000):         # checkout hears nothing and asks again
            for way, p in (to_db("SYN"), to_app("SYN-ACK")):
                passes(gate, door, way, p, start + 604)
    else:
        gate = NetworkAcl(INTO, EXIT)
        for now, (way, p) in [(604, to_db("SYN")), (604, to_app("SYN-ACK")), (1216, to_db("ACK")),
                              (1226, to_db("query")), (3226, to_app("answer")), (3838, to_db("ACK"))]:
            passes(gate, door, way, p, now)
