# Exercise 1: a filter for single flags, like tcpdump's tcp[tcpflags].
from step3 import *


def wanted(records, bits):
    return [r for r in records if (p := parse(r[1])) and p["flags"] & bits]


with tempfile.TemporaryDirectory() as folder:
    client = read(both(folder, download())[1])
print("with SYN:")
show(wanted(client, 0x02))
print("with RST:", len(wanted(client, 0x04)), "   with PSH:", len(wanted(client, 0x08)))
