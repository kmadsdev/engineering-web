# Step 2: a nurse in every room.
# Run: python3 step2.py
import socket, threading
from step1 import Tablet, answer

def visit(room):
    try:
        with room, room.makefile("r", errors="replace") as lines:
            for line in lines: room.sendall(answer(line.strip()).encode())
    except OSError: pass

def serve(door):
    while True:
        room, _ = door.accept()
        threading.Thread(target=visit, args=(room,), daemon=True).start()

if __name__ == "__main__":
    door = socket.create_server(("127.0.0.1", 0), backlog=128); port = door.getsockname()[1]
    threading.Thread(target=serve, args=(door,), daemon=True).start()
    rooms = [Tablet(port) for _ in range(50)]
    for r in rooms: r.send("light\n")
    assert all(r.line() == "noted: light" for r in rooms)      # now all 50 are being served
    rooms[23].send("water\n"); print("room 23:", rooms[23].line())
    print("threads in the server:", threading.active_count() - 1)   # all but the demo's own
