# Step 4: the whole way, and who is the caller? Run: python3 step4.py          break it: python3 step4.py leftmost
import sys
from ipaddress import ip_address, ip_network
from step1 import Bad, read_head, values
from step3 import forward

TRUSTED = [ip_network("203.0.113.0/24"), ip_network("10.20.0.0/24")]   # CDN, gateways

ACCOUNTS = {"Bearer bruno-token": "acct_9BRUNO77", "Bearer livia-token": "acct_5H8T2LWC"}

def leftmost(peer, chain):                    # wrong: the left end belongs to the caller
    return chain.split(",")[0].strip()

def client_ip(peer, chain):                   # from the right, until the first machine that isn't ours
    for hop in reversed([h.strip() for h in chain.split(",") if h.strip()] + [peer]):
        try:
            if not any(ip_address(hop) in net for net in TRUSTED):
                return hop
        except ValueError:                    # not an address: stop believing
            break
    return None                               # no caller found: refuse, don't guess

def journey(raw_head, caller):
    """The head at each stop: as sent, as the gateway gets it, as the service gets it."""
    at_gateway = forward(raw_head, b"", caller, "cdn")
    token = values(read_head(at_gateway.encode())[1], "authorization")
    if not token or token[0] not in ACCOUNTS:                          # the gateway looks up the token
        raise Bad("401 no valid token")
    at_service = forward(at_gateway.encode(), b"", "203.0.113.20", "gw3", [("orchard-account", ACCOUNTS[token[0]]), ("x-request-id", "req_51c0")])
    return [raw_head.decode(), at_gateway, at_service]

BRUNO = (b"GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1\r\nHost: api.orchard.example\r\nConnection: keep-alive\r\nAuthorization: Bearer bruno-token\r\n"
         b"X-Forwarded-For: 192.0.2.66\r\nOrchard-Account: acct_1ADMIN00\r\n\r\n")

def limit(who, requests, bucket=100):
    """How many of the requests pass if each address may send 100."""
    used, passed = {}, 0
    for i in range(requests):
        address = who("10.20.0.8", f"192.0.2.{i % 250}, 198.51.100.7, 203.0.113.20")
        used[address] = used.get(address, 0) + 1
        passed += used[address] <= bucket
    return passed

if __name__ == "__main__":
    if sys.argv[1:] == ["leftmost"]:
        for who in (leftmost, client_ip):
            print(f"{who.__name__:9}: {limit(who, 20_000):6,} of 20,000 requests of one caller pass a limit of 100 per address")
        assert limit(client_ip, 20_000) == 100 and limit(leftmost, 20_000) == 20_000
    else:
        assert client_ip("10.20.0.8", "") is client_ip("10.20.0.8", "unknown") is None
        for stop, head in zip(("sent by Bruno", "at the gateway", "at the service"), journey(BRUNO, "198.51.100.7")):
            print(f"--- {stop}\n" + head.strip())
        chain = values(read_head(head.encode())[1], "x-forwarded-for")[0]
        print("--- who is it?")
        for name, peer, line in (("through the gateway", "10.20.0.8", chain), ("around the gateway", "198.51.100.7", "192.0.2.66")):
            print(f"{name}: leftmost {leftmost(peer, line)}, from the right {client_ip(peer, line)}")
            assert client_ip(peer, line) == "198.51.100.7"
        try:
            journey(BRUNO.replace(b"bruno-token", b"guess"), "198.51.100.7")
        except Bad as why:
            print("with a guessed token:", why)
