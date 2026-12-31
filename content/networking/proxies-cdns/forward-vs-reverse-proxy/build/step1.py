# Step 1: Dina, a forward proxy, between a family and a stall. Run: python3 step1.py
from house import *

class Proxy(Machine):
    def next_request(self, me, path, host, slip):   # the new order that a proxy writes
        ends_here = {"connection", "keep-alive", "te", "upgrade", "proxy-connection", "proxy-authorization", "proxy"}
        ends_here |= {n.strip().lower() for n in self.listed("Connection").split(",")}
        ours = {"host", "via", "x-forwarded-for"}
        kept = [f"{n}: {v}" for n, v in self.headers.items() if n.lower() not in ends_here | ours]
        via = ", ".join(filter(None, [self.listed("Via"), f"1.1 {me.lower()}"]))
        return "\r\n".join([f"GET {path} HTTP/1.1", f"Host: {host}", *kept, f"Via: {via}",
                            f"X-Forwarded-For: {slip}", "Connection: close", "", ""]).encode()

class Dina(Proxy):                                  # the forward proxy
    def do_GET(self):
        if self.odd():
            return
        found = re.fullmatch(r"http://([A-Za-z0-9.-]+)(/.*)", self.path)
        if not found:
            return self.say(400, "Dina: which shop? I need the full address")
        host, path = found[1].lower(), found[2]
        if "chocolate" in unquote(path).lower():
            return self.say(403, "Dina: no chocolate before dinner")
        if host + ":80" not in INTERNET:
            return self.say(502, "Dina: I can't find that shop")
        try:                                        # her slip says who asked her, not what they claim
            reply = ask("Dina", "market", INTERNET[host + ":80"], self.next_request("Dina", path, host, self.address()))
        except OSError:
            return self.say(502, "Dina: the shop doesn't answer")
        self.close_connection = True
        self.wfile.write(reply.replace(b"\r\n", b"\r\nVia: 1.1 dina\r\n", 1))

if __name__ == "__main__":
    INTERNET["www.market.example:80"] = listen(Stall)
    dina = listen(Dina)
    for path in ("/apples", "/chocolate"):
        reply = order("Lund", path, dina).splitlines()
        print(f"Lund asks for {path}: {reply[0]} | {reply[-1]}")
    print(f"requests that left the house: {sum(me == 'Dina' for me, _, _ in WIRES)}")
