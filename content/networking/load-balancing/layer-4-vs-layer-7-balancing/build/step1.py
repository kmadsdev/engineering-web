# Step 1: Bogdan. He reads the plate, wraps the packet and waves it on. Run: python3 step1.py
import socket, struct, threading

SYN, DATA, RST = 1, 2, 3                                # open a connection, go on with it, "I don't know you"

def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 0))
    return s

class Yard(threading.Thread):                           # a machine behind the gate. It knows only connections opened here
    def __init__(self, name, street):
        super().__init__(daemon=True)
        self.name, self.street, self.inside, self.known = name, street, udp(), {}
        self.start()

    def run(self):
        while True:
            box = self.inside.recv(2048)                # 6 bytes from Bogdan (who asked), then the packet, untouched
            if len(box) < 9:                            # not from Bogdan
                continue
            client = socket.inet_ntoa(box[:4]), struct.unpack("!H", box[4:6])[0]
            plate, kind = struct.unpack("!HB", box[6:9])
            if kind == SYN:
                self.known[plate] = 0
            if plate in self.known:
                self.known[plate] += 1
                answer = struct.pack("!HB", plate, kind) + f"{self.name}, packet {self.known[plate]}".encode()
            else:
                answer = struct.pack("!HB", plate, RST) + f"{self.name} doesn't know plate {plate}".encode()
            self.street.sendto(answer, client)          # by the back gate: sent from the public address, past Bogdan

class Gate(threading.Thread):                           # layer 4: it reads 2 bytes and never the rest
    def __init__(self, yards, choose):
        super().__init__(daemon=True)
        self.street, self.yards, self.choose, self.seen = udp(), yards, choose, 0
        self.address = self.street.getsockname()

    def run(self):
        while True:
            packet, client = self.street.recvfrom(1400)
            if len(packet) < 3:                         # too short to have a plate
                continue
            self.seen += 1
            yard = self.choose(struct.unpack("!H", packet[:2])[0])
            box = socket.inet_aton(client[0]) + struct.pack("!H", client[1]) + packet
            yard.inside.sendto(box, yard.inside.getsockname())

class Bus:                                              # a client with one connection
    def __init__(self, plate, gate):
        self.plate, self.gate, self.sock = plate, gate, udp()
        self.sock.settimeout(5)

    def ride(self, kind, text=b""):
        self.sock.sendto(struct.pack("!HB", self.plate, kind) + text, self.gate)
        answer, sender = self.sock.recvfrom(2048)
        assert sender == self.gate                      # the client only ever sees the public address
        return "RST: " * (answer[2] == RST) + answer[3:].decode()

def rule(plate, yards):                                 # the remainder: 41 / 4 leaves 1, so yard 1
    return yards[(plate - 1) % len(yards)]

def castle(choose=None, n=4):
    yards = []
    gate = Gate(yards, choose or (lambda plate: rule(plate, yards)))
    yards += [Yard(f"yard {i + 1}", gate.street) for i in range(n)]
    gate.start()
    return gate, yards

if __name__ == "__main__":
    gate, yards = castle()
    for plate in (41, 38, 39):
        bus = Bus(plate, gate.address)
        print(f"plate {plate}:", "  |  ".join([bus.ride(SYN), bus.ride(DATA, b"the dungeon, please"), bus.ride(DATA, b"the tower")]))
    print(f"Bogdan saw {gate.seen} packets come in and 0 answers go out. He remembers nothing")
