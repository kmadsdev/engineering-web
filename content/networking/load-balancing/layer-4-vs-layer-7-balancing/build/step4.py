# Step 4: five o'clock. A download of 10 pieces has got 3 when its proxy has to go.
# Run: python3 step4.py kill (or: drain, deadline)
import socket, sys, threading

PIECES = 10

class Desk:                                             # sends the next piece when the client asks for it
    def __init__(self):
        self.door = socket.create_server(("127.0.0.1", 0))
        self.door.settimeout(0.02)                      # look up from the door now and then
        self.closing, self.shut = threading.Event(), threading.Event()
        self.address, self.open, self.free = self.door.getsockname(), set(), threading.Condition()
        threading.Thread(target=self.accept, daemon=True).start()

    def accept(self):
        while not self.closing.is_set():
            try: line, _ = self.door.accept()
            except socket.timeout: continue
            line.settimeout(None)
            with self.free: self.open.add(line)
            threading.Thread(target=self.work, args=(line,), daemon=True).start()
        self.door.close(); self.shut.set()

    def work(self, line):
        try:
            for i in range(PIECES):
                if line.recv(1) != b"?": break
                line.sendall(b"%d" % i)
        except OSError: pass
        with self.free:
            self.open.discard(line); line.close(); self.free.notify_all()

    def leave(self, wait):                              # shut the door, wait for those inside, but not forever
        self.closing.set(); self.shut.wait()
        with self.free:
            self.free.wait_for(lambda: not self.open, timeout=wait)
            cut = list(self.open)
        for line in cut: line.shutdown(socket.SHUT_RDWR)
        return len(cut)

def main(way):
    desk, got, result = Desk(), 0, []
    client = socket.create_connection(desk.address, timeout=5)
    def piece():
        try: client.sendall(b"?"); return len(client.recv(1))
        except OSError: return 0
    for _ in range(3): got += piece()
    wait = {"kill": 0, "drain": 30, "deadline": 0.3}[way]
    leaving = threading.Thread(target=lambda: result.append(desk.leave(wait)))
    leaving.start()
    if way != "drain": leaving.join()                   # killed, or a client that sits still until the deadline
    else:
        desk.shut.wait()
        try: socket.create_connection(desk.address, timeout=5); print("a new client got in")
        except OSError: print("a new client: refused here, the gate sends it to another proxy")
    while got < PIECES and piece(): got += 1
    leaving.join()
    print(f"{way}: the download has {got} of {PIECES} pieces, {result[0]} cut off")
    return got

if __name__ == "__main__":
    ways = {"kill": 3, "drain": 10, "deadline": 3}
    if len(sys.argv) != 2 or sys.argv[1] not in ways:
        sys.exit("Say how the desk closes: " + ", ".join(ways))
    assert main(sys.argv[1]) == ways[sys.argv[1]]
