# Step 3: one nurse, a panel, and a note on every door.
# Run: python3 step3.py
import errno, hashlib, selectors, socket, threading
from step1 import Tablet, answer
READ, WRITE = selectors.EVENT_READ, selectors.EVENT_WRITE

reading = threading.Event()                              # tells the demos that the work has begun

def heart():                                             # a tenth of a second of computing
    reading.set()
    return "heart: " + hashlib.pbkdf2_hmac("sha256", b"strip of room 12", b"salt", 700_000).hex()[:8] + "\n"

class Room:
    def __init__(self, sock):
        self.sock, self.inbox, self.outbox, self.busy = sock, bytearray(), bytearray(), False

class Ward:
    LONGEST = 100                                        # bytes in one line
    def __init__(self):
        self.door = socket.create_server(("127.0.0.1", 0), backlog=128); self.door.setblocking(False)
        self.port = self.door.getsockname()[1]
        self.panel = selectors.DefaultSelector()         # kqueue on a Mac, epoll on Linux
        self.panel.register(self.door, READ, None)
        self.rooms, self.door_shut = set(), False

    def turn(self):
        for key, lamp in self.panel.select():            # the only place where it sleeps
            if key.fileobj is self.door: self.admit()
            elif lamp & WRITE: self.speak(key.data)
            else: self.listen(key.data)

    def admit(self):
        try: sock, _ = self.door.accept()
        except OSError as e:                             # hung up already, or no descriptor is free
            if e.errno in (errno.EMFILE, errno.ENFILE) and self.rooms:       # its lamp would stay on, and the loop spin
                self.panel.unregister(self.door); self.door_shut = True      # until somebody leaves
            return
        sock.setblocking(False); room = Room(sock); self.rooms.add(room)
        self.panel.register(sock, READ, room)

    def listen(self, room):
        try: data = room.sock.recv(4096)                 # what is there, never more
        except BlockingIOError: return
        except OSError: data = b""
        if not data: return self.leave(room)
        room.inbox += data; self.work(room)

    def work(self, room):                                # whole lines only, and one answer at a time
        while b"\n" in room.inbox and not room.outbox and not room.busy:
            line, _, rest = room.inbox.partition(b"\n"); room.inbox = rest
            if len(line) > self.LONGEST: return self.leave(room)
            self.handle(room, line.decode(errors="replace").strip())
            if room not in self.rooms: return
        if not room.busy and b"\n" not in room.inbox and len(room.inbox) > self.LONGEST: self.leave(room)

    def handle(self, room, line):
        if line == "log": room.outbox += b"02:00 quiet\n" * 250_000      # 3 MB
        elif line == "heart": room.outbox += heart().encode()            # blocks everybody, see step 4
        else: room.outbox += answer(line).encode()
        self.speak(room, go_on=False)

    def speak(self, room, go_on=True):
        try: sent = room.sock.send(room.outbox)          # as much as the send buffer takes
        except BlockingIOError: sent = 0
        except OSError: return self.leave(room)
        del room.outbox[:sent]
        self.panel.modify(room.sock, WRITE if room.outbox else READ, room)   # which lamp to wait for
        if go_on and not room.outbox: self.work(room)

    def leave(self, room):
        self.rooms.discard(room); self.panel.unregister(room.sock); room.sock.close()
        if self.door_shut: self.panel.register(self.door, READ, None); self.door_shut = False

def start(ward):
    def loop():
        while True: ward.turn()
    threading.Thread(target=loop, daemon=True).start(); return ward

if __name__ == "__main__":
    ward = start(Ward()); rooms = [Tablet(ward.port) for _ in range(50)]
    rooms[7].send("blan"); rooms[23].send("water\n"); print("room 23:", rooms[23].line())
    rooms[12].send("log\n"); assert rooms[12].sock.recv(1) == b"0"       # it asks for 3 MB and stops reading
    rooms[23].send("light\n"); print("room 23:", rooms[23].line())
    rooms[7].send("ket\n"); print("room 7: ", rooms[7].line())
    left = [len(r.outbox) for r in list(ward.rooms) if r.outbox]
    print("rooms with a waiting answer:", len(left), "| threads in the server:", threading.active_count() - 1)
    got = 1
    while got < 3_000_000: got += len(rooms[12].sock.recv(65536))
    print("room 12 got", f"{got:,} bytes")
