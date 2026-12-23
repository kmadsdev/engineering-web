# Exercise 3: which rule does nobody need? Count the first packets that each rule let in.
from ipaddress import ip_address, ip_network

RULES = {"checkout": ("10.40.0.0/19", 5432), "box office": ("10.40.64.0/24", 5432),
         "old report": ("10.40.80.9/32", 5432), "one laptop": ("10.40.12.0/24", 5432)}
FLOWS = [("10.40.12.7", 5432, 9000), ("10.40.13.9", 5432, 8700), ("10.40.64.21", 5432, 240)]

for name, (net, port) in RULES.items():
    mine = [f for f in FLOWS if ip_address(f[0]) in ip_network(net) and f[1] == port]
    alone = [f for f in mine if sum(ip_address(f[0]) in ip_network(n) and f[1] == q
                                    for n, q in RULES.values()) == 1]
    total, only = sum(f[2] for f in mine), sum(f[2] for f in alone)
    print(f"{name:<11}{total:>7,} connections, {only:>6,} that no other rule allows"
          f"{'' if only else '   <- candidate'}")
