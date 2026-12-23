# Exercise 1: three clients with a port of their own choice at the same board.
from step1 import APPS, CHECKOUT, ORDERS, Packet
from step3 import EXIT, INTO, NetworkAcl

WIDE = [(100, APPS, 1024, 65535, "allow")]
for name, port in (("Linux", 41822), ("Windows", 50111), ("Windows", 61000), ("NAT gateway", 2048)):
    p = Packet("tcp", ORDERS, 5432, CHECKOUT, port, "answer")
    print(f"{name:<12}{port:>6}  32768-60999: {NetworkAcl(INTO, EXIT).judge('out', p) or 'DROP':<9}"
          f" 1024-65535: {NetworkAcl(INTO, WIDE).judge('out', p) or 'DROP'}")
