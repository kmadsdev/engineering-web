# Step 2: packet 7 gets lost. Ranges say what arrived, and the content travels again in a new packet.
# Run: python3 step2.py          python3 step2.py none
# The datagrams are real, the clock isn't: every datagram takes 100 ms on it.
import heapq, socket, sys
from step1 import FOLDERS, packet, put, read, sheet

def acks(numbers):                                     # numbers that arrived -> ACK frame with ranges, newest first
    ranges = []
    for n in sorted(numbers, reverse=True):
        if ranges and ranges[-1][0] == n + 1: ranges[-1][0] = n
        else: ranges.append([n, n])
    out = b"\x02" + put(ranges[0][1]) + put(0) + put(len(ranges) - 1) + put(ranges[0][1] - ranges[0][0])
    for above, (low, high) in zip(ranges, ranges[1:]):
        out += put(above[0] - high - 2) + put(high - low)
    return out

def spans(ranges): return ", ".join(f"{a} to {b}" if a < b else str(a) for a, b in reversed(ranges))

class Clock:                                           # hands out what is due next, and carries datagrams for 100 ms
    def __init__(self, now): self.now, self.due, self.order = now, [], 0
    def at(self, time, what, *args):
        self.order += 1
        heapq.heappush(self.due, (time, self.order, what, args))
    def send(self, sender, data, address, arrives, *args):
        sender.sendto(data, address)
        self.at(self.now + 100, arrives, *args)
    def run(self):
        while self.due:
            self.now, _, what, args = heapq.heappop(self.due)
            what(*args)

def port():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 0)); s.settimeout(2)
    return s

def get(sock):                                         # one datagram, or None if it isn't one of ours
    try: return read(sock.recv(2048))
    except ValueError: return None

SIZE = 500                                             # bytes per sheet
PLAN = [[(0, 1)], [(4, 1)], [(8, 1)], [(0, 2)], [(4, 2)], [(8, 2)], [(0, 3), (4, 3)], [(8, 3)], [(0, 4)], [(4, 4), (8, 4)]]

def main(lost):
    clock, phone, server = Clock(300), port(), port()
    cid, flying, arrived, folders, read_to = b"\x5e\x1f\0\0\0\0\0\1", {}, set(), {}, {s: 0 for s in FOLDERS}

    def send(number, sheets):                          # the server's side
        frames = b"".join(sheet(s, (k - 1) * SIZE, f"{FOLDERS[s]} {k} ".encode().ljust(SIZE, b"."), k == 4) for s, k in sheets)
        flying[number] = sheets
        names = " + ".join(f"{FOLDERS[s]} {k}" for s, k in sheets)
        print(f"{clock.now} ms  server sends packet {number:2}: {names}{'   LOST' if number == lost else ''}")
        if number != lost: clock.send(server, packet(cid, number, frames), phone.getsockname(), phone_gets)

    def server_gets():
        for _, ranges in read(server.recv(2048))[2]:
            for n in list(flying):
                if any(a <= n <= b for a, b in ranges): del flying[n]
            for n in [n for n in flying if n <= ranges[0][1] - 3]:         # three later ones have arrived
                print(f"{clock.now} ms  server reads: {spans(ranges)} arrived, so {n} is lost")
                send(11, flying.pop(n))                # the same sheets, a new number

    def phone_gets():
        _, number, frames = read(phone.recv(2048))
        arrived.add(number)
        for _, s, offset, data, _ in frames:
            folders.setdefault(s, {})[offset] = data
            while read_to[s] in folders[s]: read_to[s] += SIZE             # read on while nothing is missing
            if read_to[s] == 4 * SIZE: print(f"{clock.now} ms  phone has read all of {FOLDERS[s]}")
        clock.send(phone, packet(cid, number, acks(arrived)), server.getsockname(), server_gets)

    for i, sheets in enumerate(PLAN): clock.at(300 + 5 * i, send, i + 1, sheets)
    clock.run()
    assert all(v == 4 * SIZE for v in read_to.values())

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["none"]): sys.exit("run it as: python3 step2.py, or python3 step2.py none")
    main(None if sys.argv[1:] else 7)
