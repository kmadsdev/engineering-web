"""Answers to the exercises. Run: python3 answers.py 1 (or 3, 4, 5)."""
import sys, time
from step2 import Server, Timed
from step3 import Cluster, Node, share, slot

def one():
    s = slot("sku:31007")
    print(f"slot {s}, node {share(6)[s]} of 6, node {share(3)[s]} of 3")

def three():                                        # a note with an end corrects itself
    copy = Timed()                                  # the copy never heard of the DEL
    copy.run([b"SET", b"sku:88121", b"59", b"PX", b"300"])
    shop = Cluster({1: Server(copy).port}, [1] * 16384)
    print("after the failover:", shop.ask("GET", "sku:88121"))
    time.sleep(0.35)
    print("after the end:     ", shop.ask("GET", "sku:88121"), " so the shop loads 49")

def four():                                         # the guard at the office
    plan, allowed = share(3), 360                   # 12 of 100 reads, like Maré's database
    keys = [f"sku:{n}" for n in range(88000, 91000)]
    loads = sum(plan[slot(key)] == 2 for key in keys)          # node 2 is dead
    print(f"{loads} loads wanted, {min(loads, allowed)} served, {max(0, loads - allowed)} of {len(keys)} readers hear: not now")

def five(move):                                     # a fourth node, with or without its notes
    plan = share(3)
    stores = {n: Node(plan, n) for n in (1, 2, 3, 4)}
    shop = Cluster({n: Server(stores[n]).port for n in stores}, plan)
    keys = [f"sku:{n}" for n in range(88000, 91000)]
    for key in keys:
        shop.ask("SET", key, 59)
    for s in range(0, 16384, 4):                    # every fourth slot goes to node 4
        if move:
            old = stores[plan[s]].notes
            for key in [k for k in old if slot(k) == s]:
                stores[4].notes[key] = old.pop(key)
        plan[s] = 4                                 # all nodes know it now, the client doesn't
    misses = sum(shop.ask("GET", key) is None for key in keys)
    print(f"{'notes moved' if move else 'plan changed only':18} {misses:4} misses, {shop.moved} redirects")

which = sys.argv[1] if len(sys.argv) > 1 else "1"
if which == "5":
    five(False)
    five(True)
else:
    {"1": one, "3": three, "4": four}[which]()
