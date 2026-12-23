# Step 1: a list of rules, and nobody who remembers anything.
from collections import namedtuple
from ipaddress import ip_address, ip_network

Packet = namedtuple("Packet", "proto src sport dst dport flag")   # five numbers and a flag
CHECKOUT, ORDERS, APPS = "10.40.12.7", "10.40.96.15", "10.40.0.0/19"

def allowed(rules, other, port):              # one rule: a range of addresses, first and last port
    return any(ip_address(other) in ip_network(net) and low <= port <= high
               for net, low, high in rules)

IN = [(APPS, 5432, 5432)]                     # who may call the database
OUT = []                                      # the database calls nobody

syn = Packet("tcp", CHECKOUT, 41822, ORDERS, 5432, "SYN")
reply = Packet("tcp", ORDERS, 5432, CHECKOUT, 41822, "SYN-ACK")

if __name__ == "__main__":
    print("SYN     in: ", allowed(IN, syn.src, syn.dport))
    print("SYN-ACK out:", allowed(OUT, reply.dst, reply.dport))
