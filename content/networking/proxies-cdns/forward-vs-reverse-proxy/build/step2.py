# Step 2: Cem, a reverse proxy in front of the stalls. Stall 17 is closed. Run: python3 step2.py
from step1 import *

SELLS = {"/apples": ["stall 17", "stall 31"]}       # nobody outside ever sees this list
PORT = {"stall 17": 1}                              # port 1 of this computer: nobody listens there

class Cem(Proxy):
    def do_GET(self):
        if self.odd():
            return
        if self.headers["Host"].lower() != "www.market.example" or not self.path.startswith("/"):
            return self.say(404, "Cem: that isn't this hall")
        slip = ", ".join(filter(None, [self.listed("X-Forwarded-For"), self.address()]))
        for name in SELLS.get(self.path.split("?")[0], []):
            try:                                    # he chooses the stall, the customer doesn't
                reply = ask("Cem", name, PORT[name], self.next_request("Cem", self.path, "www.market.example", slip))
            except OSError:
                print(f"Cem: {name} doesn't open, I try the next one")
                continue
            self.close_connection = True
            return self.wfile.write(reply)
        self.say(502, "Cem: no stall can serve that")

if __name__ == "__main__":
    PORT["stall 31"] = listen(Stall)
    INTERNET["www.market.example:80"] = listen(Cem)
    reply = order("Lund", "/apples", listen(Dina))
    for number, (me, to, request) in enumerate(WIRES, 1):
        print(f"\nWire {number}: {me} -> {to}, {len(request)} bytes\n{request.decode().strip()}")
    print(f"\nThe Lunds get: {reply.splitlines()[-1]}")
