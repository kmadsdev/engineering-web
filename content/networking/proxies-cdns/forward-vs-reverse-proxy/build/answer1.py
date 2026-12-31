# Exercise 1: one walk for three families. Run: python3 answer1.py
from step1 import *

if __name__ == "__main__":
    shelf = {}
    class Sharing(Dina):
        def do_GET(self):
            if self.path not in shelf:
                self.wfile, wire = Copy(self.wfile), self.wfile
                super().do_GET()
                if self.wfile.data.startswith(b"HTTP/1.1 200 "):
                    shelf[self.path] = self.wfile.data
                self.wfile = wire
            else:
                self.close_connection = True
                self.wfile.write(shelf[self.path])
    class Copy:                                     # writes, and keeps what it has written
        def __init__(self, wire): self.wire, self.data = wire, b""
        def write(self, part): self.data += part; return self.wire.write(part)
        def __getattr__(self, name): return getattr(self.wire, name)
    INTERNET["www.market.example:80"] = listen(Stall)
    dina = listen(Sharing)
    for family in ("Lund", "Brandt", "Okafor"):
        print(family, "gets", order(family, "/apples", dina).splitlines()[-1])
    print("walks to the market:", sum(me == "Dina" for me, _, _ in WIRES))
    assert sum(me == "Dina" for me, _, _ in WIRES) == 1
