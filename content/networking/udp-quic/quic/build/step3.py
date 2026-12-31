# Step 3: the phone moves to another network in the middle of a photo of 100 sheets.
# Run: python3 step3.py          python3 step3.py stay        python3 step3.py 702
import os, sys
from step1 import packet, read, sheet
from step2 import Clock, acks, get, port, spans

SHEETS, SIZE, FULL = 100, 1000, 1200
FILE = [bytes.fromhex(f"c0ffee000000000{i}") for i in (1, 2)]              # what the phone writes on its packets
MINE = [bytes.fromhex(f"5e1f00000000000{i}") for i in (1, 2)]              # what the server writes on its own

class Server:
    def __init__(self, clock, sheets, delivered, limit=True, say=print):
        self.clock, self.sock, self.limit, self.delivered, self.say = clock, port(), limit, delivered, say
        self.todo, self.last, self.flying, self.number = list(range(1, sheets + 1)), sheets, {}, 0
        self.address, self.path, self.ticking, self.newest = None, 0, False, 0
        self.proven, self.got, self.sent, self.secret = False, 0, 0, None

    def out(self, frames, k=None):                     # False if the limit forbids it
        data = packet(MINE[self.path], self.number + 1, frames)
        if self.limit and not self.proven and self.sent + len(data) > 3 * self.got: return False
        self.number += 1; self.sent += len(data)
        if k: self.flying[self.number] = k
        self.clock.send(self.sock, data, self.address, self.delivered, self.path)
        return True

    def start(self):
        if not self.ticking: self.ticking = True; self.tick()

    def tick(self):                                    # one packet every 5 ms, as long as there's something to send
        if not self.todo: self.ticking = False; return
        k = self.todo[0]
        if self.out(sheet(0, (k - 1) * SIZE, b"." * SIZE, k == self.last), k):
            self.todo.pop(0); self.clock.at(self.clock.now + 5, self.tick)
        else:
            self.ticking = False
            self.say(f"{self.clock.now} ms  server stops: {self.got} bytes came from this address, {self.sent} went there")

    def arrive(self):
        data, sender = self.sock.recvfrom(2048)
        try: cid, number, frames = read(data)
        except ValueError: return
        if cid not in FILE: return                     # nobody we know
        if number <= self.newest: return               # a copy, or late. Real QUIC still reads a late one, but never moves for it
        self.newest = number
        if sender != self.address:                     # known connection, new address: send a test first
            self.say(f"{self.clock.now} ms  server gets {len(data)} bytes for connection ..{cid[-1]:02x} from a new address")
            self.address, self.path, self.proven, self.got, self.sent = sender, FILE.index(cid), False, len(data), 0
            self.secret = os.urandom(8)
            self.out((b"\x1a" + self.secret).ljust(FULL - 13, b"\0"))
        else: self.got += len(data)
        for frame in frames:
            if frame[0] == "tested" and frame[1] == self.secret and not self.proven:
                self.proven = True
                self.say(f"{self.clock.now} ms  server has its test back: the address is real")
            if frame[0] == "ack" and frame[1][0][1] <= self.number:        # a packet that was never sent can't have arrived
                for n in list(self.flying):
                    if any(a <= n <= b for a, b in frame[1]): del self.flying[n]
                gone = [n for n in self.flying if n <= frame[1][0][1] - 3]
                if gone:
                    self.say(f"{self.clock.now} ms  server reads: {spans(frame[1])} arrived, lost: {spans([(gone[0], gone[-1])])}")
                    self.todo = sorted(self.flying.pop(n) for n in gone) + self.todo
        self.start()

def run(move=422, say=print):                          # returns when each sheet arrived
    clock, arrived, times, before = Clock(200), set(), {}, [0]
    phone = {"sock": port(), "path": 0, "number": 0}

    def send(frames, size=FULL):                       # filled up with zeros, which are PADDING frames
        phone["number"] += 1
        data = packet(FILE[phone["path"]], phone["number"], frames).ljust(size, b"\0")
        clock.send(phone["sock"], data, server.sock.getsockname(), server.arrive)

    def delivered(path):
        if path != phone["path"]: return               # it went to the old address, where nobody lives now
        _, number, frames = get(phone["sock"])
        arrived.add(number)
        if frames[0][0] == "test": send(b"\x1b" + frames[0][1] + acks(arrived))
        else:
            if path and len(times) == before[0]: say(f"{clock.now} ms  phone gets the first sheet at the new address")
            times.setdefault(frames[0][2] // SIZE + 1, clock.now)
            send(acks(arrived), 0)

    def moves():
        say(f"{clock.now} ms  phone leaves the Wi-Fi with {len(times)} of {SHEETS} sheets and writes from its new address")
        phone["sock"], phone["path"] = port(), 1
        before[0] = len(times)
        send(acks(arrived))

    server = Server(clock, SHEETS, delivered, say=say)
    server.address, server.proven = phone["sock"].getsockname(), True      # the handshake has proven the first address
    send(sheet(0, 0, b"GET photo", True))
    if move: clock.at(move, moves)
    clock.run()
    return times

if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) == 2 else "422" if len(sys.argv) == 1 else ""
    if word != "stay" and word not in map(str, range(401, 881)): sys.exit("give nothing, stay, or a time from 401 to 880")
    times = run(None if word == "stay" else int(word))
    assert len(times) == SHEETS
    print(f"{max(times.values())} ms  phone has all {len(times)} sheets")
