# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
from ipaddress import ip_network
import step4
from step1 import Bad, read_head, values
from step3 import THIS_HOP, forward

def one():                                          # a limit before anything is parsed
    def limited(raw, peer, most=8192):
        if len(raw) > most:
            raise Bad(f"431 {len(raw):,} B of header lines, {most:,} allowed")
        return forward(raw, b"", peer, "cdn")
    head = "GET /orders HTTP/1.1\r\nHost: shop.example\r\nAuthorization: Bearer "
    for groups in (170, 200):                       # each group name makes the token 44 characters longer
        try:
            limited((head + "t" * (274 + 44 * groups)).encode(), "198.51.100.7")
            print(f"{groups} groups: passed")
        except Bad as why:
            print(f"{groups} groups: {why}")

def two():                                          # a third machine of ours, 10.30.0.5, appears behind the gateway
    chain, peer = "192.0.2.66, 198.51.100.7, 203.0.113.20, 10.20.0.8", "10.30.0.5"
    print("always the 2nd entry from right:", chain.split(", ")[-2])
    print("networks, new one forgotten    :", step4.client_ip(peer, chain))
    step4.TRUSTED.append(ip_network("10.30.0.0/24"))
    print("networks, new one added        :", step4.client_ip(peer, chain))

def three():                                        # Connection: close, X-Forwarded-For
    sent = [("connection", "close, X-Forwarded-For"), ("host", "shop.example")]
    def strip(fields):
        named = {n.strip().lower() for v in values(fields, "connection") for n in v.split(",")}
        return [(n, v) for n, v in fields if n not in named | THIS_HOP]
    add = lambda fields: fields + [("x-forwarded-for", "198.51.100.7")]
    print("adds, then strips:", values(strip(add(sent)), "x-forwarded-for"))
    print("strips, then adds:", values(add(strip(sent)), "x-forwarded-for"))

def four():                                         # Set-Cookie joined with a comma, then taken apart again
    lines = ["sid=31d4; Expires=Wed, 23 Dec 2026 09:00:00 GMT", "lang=pt"]
    print(f"sent {len(lines)} lines, joined and split again: {len(', '.join(lines).split(', '))} parts")
    for part in ", ".join(lines).split(", "):
        print("  ", part)

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
