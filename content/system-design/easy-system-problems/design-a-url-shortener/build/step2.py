# Step 2: the window opens. POST /links makes a name, GET /name answers with a redirect.
import re, socket, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import open_book, resolve, shorten

class Window(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    status = 302                             # 302: ask again next time. 301: for good

    def do_POST(self):
        size = self.headers["Content-Length"] or ""
        url = self.rfile.read(int(size)).decode("latin-1") if re.fullmatch("[0-9]{1,4}", size) else ""
        if not re.fullmatch("https?://[!-~]+", url):         # no space, and above all no line break
            return self.answer(400, None)
        self.answer(201, "/" + shorten(self.server.db, url))

    def do_GET(self):
        try:
            url = resolve(self.server.db, self.path[1:])
        except ValueError:                   # a character that no name has
            url = None
        self.server.clicks += url is not None
        self.answer(self.status if url else 404, url)

    def answer(self, status, location):
        self.send_response(status)
        if location:
            self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass

def start(status=302):
    server = ThreadingHTTPServer(("127.0.0.1", 0), type("W", (Window,), {"status": status}))
    server.db, server.clicks = open_book(), 0
    server.db.execute("INSERT INTO links VALUES (811, 'https://example.com/the-box-before')")
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def talk(server, text):                      # send exactly these bytes, return the answer
    with socket.create_connection(server.server_address) as s:
        s.sendall(text.replace("\n", "\r\n").encode())
        s.shutdown(socket.SHUT_WR)
        return b"".join(iter(lambda: s.recv(4096), b"")).decode()

if __name__ == "__main__":
    server = start()
    url = "https://example.com/nowak/mill-lane-4"
    for question in (f"POST /links HTTP/1.1\nHost: curto.example\nContent-Length: {len(url)}\n\n{url}",
                     "GET /D6 HTTP/1.1\nHost: curto.example\n\n",
                     "GET /D7 HTTP/1.1\nHost: curto.example\n\n"):
        print("\n".join("> " + line for line in question.strip().split("\n")))
        for line in talk(server, question).strip().split("\r\n"):
            if not line.startswith(("Date", "Server")):      # they change from day to day
                print("<", line)
        print()
