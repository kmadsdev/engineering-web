# Slow motion: two laptops, both with source port 51000, to one server at the same moment.
# The book is the class Nat of build/step2.py. Run: python3 walk.py
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import CAMP, ILIAS, KIRSTEN, ROSA, Packet
from step2 import Nat

LAN, NAT, WAN, ANSWER = 1000, 20, 99_000, 100                   # us: laptop to NAT, work of the NAT, NAT to server, server


def end(e):
    return f"{e[0]}:{e[1]}"


def line(us, place, what, packet=None, lines=None):
    ends = f"{end(packet.source)} -> {end(packet.target)}" if packet else ""
    print(f"{us / 1000:10,.2f} ms  {place:9} {what:24} {ends:45} {lines if lines is not None else ''}".rstrip())


nat = Nat(CAMP, ports=range(40017, 40041), idle=350_000_000)
first, second = Packet(ILIAS, ROSA, "SYN"), Packet(KIRSTEN, ROSA, "SYN")
line(0, "laptops", "both send", first)
line(0, "", "", second)
t = LAN + NAT
a = nat.out(first, t)
line(t, "NAT", "no line, writes one", a, len(nat.lines))
b = nat.out(second, (t + NAT))
line(t + NAT, "NAT", "no line, writes one", b, len(nat.lines))
line(t + WAN, "server", "hears one address twice", a)
line(t + NAT + WAN, "server", "", b)
back = t + WAN + ANSWER + WAN + NAT
got = nat.back(Packet(ROSA, a.source, "SYN-ACK"), back)
line(back, "NAT", "finds the line", got, len(nat.lines))
got2 = nat.back(Packet(ROSA, b.source, "SYN-ACK"), (back + NAT))
line(back + NAT, "NAT", "finds the line", got2, len(nat.lines))
line(back + LAN, "laptops", "Ilias has it, sends ACK", Packet(ILIAS, ROSA, "ACK"))
done = back + LAN + LAN + NAT
nat.out(Packet(ILIAS, ROSA, "ACK"), done)
nat.out(Packet(KIRSTEN, ROSA, "ACK"), (done + NAT))
line(done, "NAT", "ACK, clock back to 0", a, len(nat.lines))
line(done + NAT, "NAT", "Kirsten's ACK too", b, len(nat.lines))
line(done + WAN, "server", "Ilias's connection is open")
assert got.target == ILIAS and got2.target == KIRSTEN and a.source != b.source
stranger = Packet(("192.0.2.66", 50123), (CAMP, 40019), "SYN")
line(5_000_000, "NAT", "no line, thrown away", stranger, len(nat.lines))
assert nat.back(stranger, 5_000_000) is None
late = done + 350_000_000
assert nat.back(Packet(ROSA, a.source, "news"), late) is None
line(late, "NAT", "350 s of silence, struck", Packet(ROSA, a.source, "news"), len(nat.lines))
