# Step 1: one nurse who stays in a room until its guest hangs up.
# Run: python3 step1.py
import socket, threading

KNOWN = {"water", "blanket", "light"}

def answer(line):
    return f"noted: {line}\n" if line in KNOWN else "unknown request\n"

def serve(door):
    while True:
        room, _ = door.accept()                          # wait for a tablet
        try:
            with room, room.makefile("r", errors="replace") as lines:
                for line in lines:                       # wait for its next line, and for nobody else
                    room.sendall(answer(line.strip()).encode())
        except OSError: pass                             # the tablet broke off, on to the next one

class Tablet:                                            # the other end, for the demos
    def __init__(self, port): self.sock = socket.create_connection(("127.0.0.1", port), 5)
    def send(self, text): self.sock.sendall(text.encode())
    def line(self, wait=5):
        self.sock.settimeout(wait); got = b""
        while not got.endswith(b"\n"):
            try: piece = self.sock.recv(1)
            except socket.timeout: return None
            if not piece: return got.decode() or None
            got += piece
        return got.decode().strip()

if __name__ == "__main__":
    door = socket.create_server(("127.0.0.1", 0)); port = door.getsockname()[1]
    threading.Thread(target=serve, args=(door,), daemon=True).start()
    seven, twenty3 = Tablet(port), Tablet(port)
    seven.send("water\n"); print("room 7: ", seven.line())
    twenty3.send("water\n"); print("room 23, while 7 stays connected:", twenty3.line(0.3))
    seven.sock.close(); print("room 23, after 7 has hung up:    ", twenty3.line())
