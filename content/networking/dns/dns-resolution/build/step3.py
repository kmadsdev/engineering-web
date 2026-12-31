# Step 3: three offices, and a porter who asks his way from the top.
# Run: python3 step3.py, or python3 step3.py mirko.photos.example
import socket, sys, threading
from step1 import question
from step2 import A, CNAME, NAMES, NS, OLDTOWN, SOA, Zone, read

CAPITAL = Zone("", [("example", NS, 172800, "ns.example"), ("ns.example", A, 172800, "203.0.113.2")])
LIPA = Zone("example", [("photos.example", NS, 86400, "ns.photos.example"),
                        ("ns.photos.example", A, 86400, "198.51.100.53")])
PLACES = {"203.0.113.1": (CAPITAL, 10), "203.0.113.2": (LIPA, 30), "198.51.100.53": (OLDTOWN, 200)}   # zone, ms there and back

class World:
    """The servers run on this computer. Real datagrams, pretended distances: each answer moves the clock."""
    home = "127.0.0.1"

    def __init__(self, places=PLACES):
        self.ms, self.asked, self.dead, self.before, self.ports, self.far = 0.0, 0, set(), {}, {}, {}
        for address, (zone, ms) in places.items():
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.bind(("127.0.0.1", 0))
            self.ports[address], self.far[address] = s.getsockname()[1], ms
            threading.Thread(target=self.serve, args=(s, zone, address), daemon=True).start()

    def where(self, address):
        return self.home, self.ports[address]

    def serve(self, s, zone, address):
        while True:
            msg, who = s.recvfrom(4096)
            if address in self.before:
                self.before[address](msg, who, s)       # somebody is faster (step 5)
            if address not in self.dead:
                try:
                    s.sendto(zone.reply(msg), who)
                except ValueError:
                    pass                                # nonsense gets no answer

class Resolver:
    def __init__(self, world, start=("203.0.113.1",), log=print):
        self.world, self.start, self.log, self.number = world, start, log, 0
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((world.home, 0))

    def send(self, address, name, kind):
        """One question, one answer. The numbers just count up: step 5 shows what's wrong with that."""
        self.number = (self.number + 1) & 0xFFFF
        self.sock.settimeout(0.3)
        self.sock.sendto(question(self.number, name, kind, recurse=False), self.world.where(address))
        while True:
            got = read(self.sock.recv(4096))
            if got["number"] == self.number:
                return got

    def ask(self, addresses, name, kind):
        for address in addresses:                       # the next one, if the first is silent
            self.world.asked += 1
            try:
                got = self.send(address, name, kind)
            except (socket.timeout, OSError, ValueError):
                self.world.ms += 400                    # pretended: how long it waits for a silent one
                self.log(f"{self.world.ms:7.0f} ms  {address:14} silent")
                continue
            self.world.ms += self.world.far[address]
            return address, got
        raise LookupError("SERVFAIL")

    def walk(self, name, kind, zone="", servers=None, depth=0):
        """Returns (records, soa). Starts at the root, or lower if it's told so."""
        servers = servers or list(self.start)
        for _ in range(20):
            if depth > 8:
                break
            address, got = self.ask(servers, name, kind)
            hits = [r for r in got["answer"] if r[0] == name and r[1] in (kind, CNAME)]
            below = [r for r in got["authority"] if r[1] == NS and inside(name, r[0]) and inside(r[0], zone) and r[0] != zone]
            if hits:
                self.log(f"{self.world.ms:7.0f} ms  {address:14} {name} is {hits[0][3]}, good for {hits[0][2]} s")
                self.keep(name, hits[0][1], hits)
                if hits[0][1] == kind:
                    return hits, None
                records, soa = self.look(hits[0][3], kind, depth + 1)          # another name: from the start
                return hits + records, soa
            if got["code"] == 3 or not below:
                if got["code"] not in (0, 3):
                    raise LookupError("SERVFAIL")
                soa = [r for r in got["authority"] if r[1] == SOA]
                self.log(f"{self.world.ms:7.0f} ms  {address:14} " + ("no such name" if got["code"] else "no such record"))
                return [], (soa[0] if soa else None)
            glue = [r for r in got["extra"] if r[1] == A and r[0] in [n[3] for n in below] and inside(r[0], zone)]
            zone = below[0][0]
            self.log(f"{self.world.ms:7.0f} ms  {address:14} ask {glue[0][0] if glue else below[0][3]}, it knows everything under {zone}")
            self.keep(zone, NS, below)
            for r in glue:
                self.keep(r[0], A, [r])
            servers = [r[3] for r in glue] or [r[3] for n in below[:2] for r in self.look(n[3], A, depth + 1)[0] if r[1] == A]
        raise LookupError("SERVFAIL")

    def look(self, name, kind=A, depth=0):
        return self.walk(name, kind, depth=depth)

    def keep(self, name, kind, records):
        pass                                            # no notebook yet

def inside(name, zone):
    return zone == "" or name == zone or name.endswith("." + zone)

if __name__ == "__main__":
    world = World()
    porter = Resolver(world)
    name = sys.argv[1].lower() if len(sys.argv) > 1 else "www.photos.example"
    for time in ("first", "second"):
        world.ms, world.asked = 2.0, 0                  # Asta's question and answer: 2 ms
        print(time, "lookup")
        try:
            porter.look(name)
        except (LookupError, ValueError) as e:
            print("  failed:", e)
        print(f"{world.ms:7.0f} ms, {world.asked} questions to others")
