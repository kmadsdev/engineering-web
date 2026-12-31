# Step 3: a station with a counter. Programs send it questions over the network, and it answers.
import os, socket, socketserver, struct, tempfile, threading
from step1 import birds, sheet
from step2 import Folder

ASK = struct.Struct(">cIqII")             # what (P = put, F = fetch), folder, number, wait in ms, bytes that follow
OK, NO = 0, 1


def receive(sock, n):
    data = b""
    while len(data) < n:
        part = sock.recv(min(n - len(data), 1 << 20))
        if not part:
            raise ConnectionError("the line is dead")
        data += part
    return data


class Station:
    def __init__(self, home, folders=(17,)):
        self.folders = {n: Folder(os.path.join(home, str(n))) for n in folders}
        self.news = {n: threading.Condition() for n in folders}           # one lock for each folder
        self.calls = 0

        class Counter(socketserver.BaseRequestHandler):
            def handle(handler):
                try:
                    while True:
                        what, n, number, wait, size = ASK.unpack(receive(handler.request, ASK.size))
                        if size > 1 << 22:
                            return                                        # nobody needs a sheet of more than 4 MB
                        raw = receive(handler.request, size)
                        code, value, data = self.answer(what, n, number, wait, raw)
                        handler.request.sendall(struct.pack(">BqI", code, value, len(data)) + data)
                except OSError:
                    pass

        socketserver.ThreadingTCPServer.daemon_threads = True
        self.server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Counter)
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def answer(self, what, n, number, wait, raw):
        if n not in self.folders:
            return NO, -1, b"no such folder"
        if what == b"P":
            return self.put(n, wait, raw)
        if what == b"F":
            return self.fetch(n, number, wait, raw)
        return NO, -1, b"unknown request"

    def put(self, n, wait, raw):
        with self.news[n]:
            try:
                first = self.folders[n].put(raw)
            except ValueError as why:
                return NO, -1, str(why).encode()
            self.calls += 1
            self.news[n].notify_all()
        return OK, first, b""

    def fetch(self, n, number, wait, who):
        with self.news[n]:
            return OK, self.folders[n].next, self.folders[n].read(number)


class Line:                               # one connection to a station
    def __init__(self, port):
        self.sock = socket.create_connection(("127.0.0.1", port))
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

    def ask(self, what, folder, number=0, wait=0, raw=b""):
        self.sock.sendall(ASK.pack(what, folder, number, wait, len(raw)) + raw)
        code, value, size = struct.unpack(">BqI", receive(self.sock, 13))
        data = receive(self.sock, size)
        if code == NO:
            raise ValueError(data.decode())
        return value, data


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        jarle = Station(home)
        post, reader = Line(jarle.port), Line(jarle.port)
        for i in range(40):
            post.ask(b"P", 17, raw=sheet([f"gull {i}"]))
        new, raw = reader.ask(b"F", 17, 38)
        print(f"{jarle.calls} calls for 40 birds. From 38 on:", list(birds(raw)), "and next time from", new)
        for folder, raw in ((18, sheet(["gull"])), (17, b"hello")):
            try:
                post.ask(b"P", folder, raw=raw)
            except ValueError as no:
                print(f"to folder {folder}, {len(raw)} bytes:", no)
