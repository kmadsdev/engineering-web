# Step 5: a server that writes every SYN down, and one that remembers nothing.
# Run: python3 cookie.py
import hashlib
import hmac
import random
import tracemalloc

SECRET = b"only the server knows this"      # os.urandom(16) in real life


def stamp(address, client_number, minute):
    """The server's first number: not random, but computed from what it would have to remember."""
    text = f"{address} {client_number} {minute}".encode()
    return int.from_bytes(hmac.new(SECRET, text, hashlib.sha256).digest()[:4], "big")


def genuine(address, client_number, ack, minute):
    return any(ack == (stamp(address, client_number, m) + 1) % 2**32 for m in (minute, minute - 1))


class Notebook:                             # what a server without cookies does
    def __init__(self):
        self.half_open = {}

    def syn(self, address, client_number):
        self.half_open[address, client_number] = random.randrange(2**32)
        return self.half_open[address, client_number]


class Cookies(Notebook):                    # has the same notebook, and never writes in it
    def syn(self, address, client_number):
        return stamp(address, client_number, minute=7)


for server in (Notebook(), Cookies()):      # a flood from addresses that never answer
    tracemalloc.start()
    for i in range(100_000):
        server.syn(f"203.0.113.{i % 256}:{i}", i)
    grown = tracemalloc.get_traced_memory()[0] / 1e6
    tracemalloc.stop()
    print(f"{type(server).__name__:<9} 100,000 forged SYNs, {len(server.half_open):>7,} entries, {grown:4.1f} MB more memory")
number = stamp("192.0.2.10:51000", 4711, minute=7)
print("real client gets number", number)
for what, args in (("its ACK, one minute later", ("192.0.2.10:51000", 4711, number + 1, 8)),
                   ("the same ACK from another address", ("203.0.113.9:51000", 4711, number + 1, 8)),
                   ("the same ACK after three minutes", ("192.0.2.10:51000", 4711, number + 1, 10))):
    print(f"  {what:<34}", "OPEN" if genuine(*args) else "refused")
