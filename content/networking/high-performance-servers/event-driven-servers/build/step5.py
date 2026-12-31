# Step 5: break it. A bell that strikes once per arrival, and three ways to answer it.
# Run: python3 step5.py once, or python3 step5.py drain, or python3 step5.py lamp
import select, socket, sys

class Panel:
    def __init__(self, sock, bell):
        if hasattr(select, "epoll"):                     # Linux
            self.p = select.epoll(); self.p.register(sock, select.EPOLLIN | (select.EPOLLET if bell else 0))
            self.wait = lambda: self.p.poll(0.2)
        else:                                            # macOS, BSD
            flags = select.KQ_EV_ADD | (select.KQ_EV_CLEAR if bell else 0); self.p = select.kqueue()
            self.p.control([select.kevent(sock, select.KQ_FILTER_READ, flags)], 0)
            self.wait = lambda: self.p.control(None, 8, 0.2)

def run(way):
    nurse, room = socket.socketpair(); nurse.setblocking(False)
    panel, note = Panel(nurse, bell=way != "lamp"), b""
    room.sendall(b"water\nblanket\n")                    # 14 bytes, one arrival
    for turn in range(1, 5):
        if not panel.wait(): print(f"turn {turn}: silence. Heard: {note}"); break
        while True:
            try: piece = nurse.recv(8)                   # she can carry 8 bytes at a time
            except BlockingIOError: print(f"turn {turn}: nothing left"); break
            note += piece; print(f"turn {turn}: {piece}")
            if way != "drain": break                     # one read, and out of the room
    if note.count(b"\n") < 2:
        room.sendall(b"light\n"); panel.wait(); print("a new line arrives, the bell strikes, she reads", nurse.recv(8))

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else ""
    if way in ("once", "drain", "lamp"): run(way)
    else: sys.exit("say how: once, drain or lamp")
