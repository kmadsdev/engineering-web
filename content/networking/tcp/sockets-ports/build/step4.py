# Step 4: the same questions to the real table of your computer. Only 127.0.0.1, no root needed.
# Run: python3 step4.py
import errno, socket

def listener(address, port=0, *options):
    s = socket.socket()
    for o in options: s.setsockopt(socket.SOL_SOCKET, o, 1)
    try: s.bind((address, port)); s.listen(8)
    except OSError: s.close(); raise
    return s

def ask(question, call):
    try: call().close(); answer = "yes"
    except OSError as e: answer = f"{errno.errorcode[e.errno]}, {e.strerror}"
    print(f"{question:<46}{answer}")

desk = listener("127.0.0.1", 0, socket.SO_REUSEADDR)      # its connections inherit the option
port = desk.getsockname()[1]
games = [socket.create_connection(("127.0.0.1", port)) for _ in range(3)]
boards = [desk.accept()[0] for _ in games]
print("local port of all three boards is the desk's:", {b.getsockname()[1] for b in boards} == {port})
print("different numbers on the players' side:      ", len({b.getpeername()[1] for b in boards}))
ask("a second desk with the same number?", lambda: listener("127.0.0.1", port))

desk.close()                                    # the server ends: it closes first, so its side rests
for b in boards: b.close()
for g in games: g.recv(1); g.close()            # recv returns nothing: the other side has ended
ask("restart at once?", lambda: listener("127.0.0.1", port))
ask("restart at once with SO_REUSEADDR?", lambda: listener("127.0.0.1", port, socket.SO_REUSEADDR))
ask("a desk in somebody else's house (192.0.2.1)?", lambda: listener("192.0.2.1"))
