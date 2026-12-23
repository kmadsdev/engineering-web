"""Step 2: notes with an end, and one thread that serves every connection in turn."""
import selectors, socket, threading, time
from step1 import Store, pack, read

class Timed(Store):
    def __init__(self):
        super().__init__()
        self.ends = {}

    def run(self, words):
        name, key = words[0].upper(), words[1] if len(words) > 1 else None
        if key in self.ends and time.monotonic() >= self.ends[key]:
            self.notes.pop(key, None)               # nobody watches the clock: the next reader finds it expired
            del self.ends[key]
        if name in (b"SET", b"DEL"):
            self.ends.pop(key, None)
        if name == b"SET" and len(words) == 5 and words[3].upper() == b"PX":
            self.ends[key] = time.monotonic() + int(words[4]) / 1000
        return super().run(words)

class Server(threading.Thread):
    def __init__(self, store):
        super().__init__(daemon=True)
        self.store, self.door = store, socket.create_server(("127.0.0.1", 0))
        self.port, self.alive = self.door.getsockname()[1], True
        self.start()

    def run(self):                                  # the event loop: whoever has bytes for us is next
        ready = selectors.DefaultSelector()
        ready.register(self.door, selectors.EVENT_READ, None)
        while self.alive:
            for item, _ in ready.select(0.02):
                if item.data is None:
                    conn = self.door.accept()[0]
                    ready.register(conn, selectors.EVENT_READ, bytearray())
                    continue
                conn, buf = item.fileobj, item.data
                try:
                    data = conn.recv(65536)
                except OSError:
                    data = b""
                if not data:
                    ready.unregister(conn)
                    conn.close()
                    continue
                buf += data
                while (found := read(buf)):         # several commands may have arrived together
                    del buf[:found[1]]
                    conn.sendall(self.store.run(found[0]))
        for item in list(ready.get_map().values()):
            item.fileobj.close()                    # the machine is gone, and all connections with it

class Client:
    def __init__(self, port):
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=5)
        self.file = self.sock.makefile("rb")

    def send(self, *words):
        self.sock.sendall(pack(*words))

    def answer(self):
        line = self.file.readline()
        if not line:
            raise ConnectionError("the node is gone")
        kind, rest = line[:1], line[1:-2]
        if kind == b"$":
            return None if rest == b"-1" else self.file.read(int(rest) + 2)[:-2].decode()
        return int(rest) if kind == b":" else rest.decode()

    def ask(self, *words):
        self.send(*words)
        return self.answer()

if __name__ == "__main__":
    server = Server(Timed())
    ana, ben = Client(server.port), Client(server.port)
    print("Ana  SET ", ana.ask("SET", "sku:88121", "red shoe 59", "PX", 200))
    print("Ben  GET ", ben.ask("GET", "sku:88121"))
    time.sleep(0.25)
    print("Ben  GET ", ben.ask("GET", "sku:88121"), " after 250 ms, the note ended at 200")
    for n in range(3):
        ana.send("SET", "n", n)                     # three commands on their way, no answer read yet
    print("Ana  pipeline ", [ana.answer() for _ in range(3)])
