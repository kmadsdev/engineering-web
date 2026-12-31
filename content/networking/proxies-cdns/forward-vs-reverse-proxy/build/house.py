# What all servers of this page share: who is who, connections, a stall, a jeweler. The steps import it, it does nothing alone
import re, socket, ssl, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote

ADDRESS = {"Lund": "10.20.0.10", "Brandt": "10.20.0.11", "Okafor": "10.20.0.12",
           "Dina": "203.0.113.7", "Cem": "10.30.0.5", "Rollo": "192.0.2.66"}
PLAYS = {}      # all of them live on 127.0.0.1 here: local port -> whose machine it plays
INTERNET = {}   # "www.market.example:80" -> its port on this computer
WIRES = []      # each request as it was sent: (from, to, bytes)

class Machine(BaseHTTPRequestHandler):
    timeout = 5                                     # seconds of silence, then the connection ends

    def log_message(self, *_): pass

    def peer(self):                                 # who has opened this connection?
        return PLAYS.get(self.client_address[1], "a stranger")

    def address(self):
        return ADDRESS.get(self.peer(), self.client_address[0])

    def say(self, status, text):
        body = (text + "\n").encode()
        self.close_connection = True
        self.wfile.write(f"HTTP/1.1 {status} {self.responses[status][0]}\r\nContent-Length: {len(body)}\r\n"
                         "Connection: close\r\n\r\n".encode() + body)

    def odd(self):                                  # a proxy never passes on what it can't read safely
        h = self.headers
        wrong = (len(h.get_all("Host", [])) != 1 or "Content-Length" in h or "Transfer-Encoding" in h
                 or not re.fullmatch(r"[!-~]+", self.path)
                 or not all(re.fullmatch(r"[A-Za-z0-9-]+", n) and re.fullmatch(r"[\t -~]*", v) for n, v in h.items()))
        if wrong:
            self.say(400, "I can't read that")
        return wrong

    def listed(self, name):
        return ", ".join(self.headers.get_all(name, []))

def listen(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def connect(me, port):
    s = socket.socket()
    s.settimeout(5)
    s.bind(("127.0.0.1", 0))
    PLAYS[s.getsockname()[1]] = me                  # known before the other side can ask
    try:
        s.connect(("127.0.0.1", port))
    except OSError:
        s.close()
        raise
    return s

def ask(me, to, port, request):
    with connect(me, port) as s:
        WIRES.append((me, to, request))
        s.sendall(request)
        return b"".join(iter(lambda: s.recv(4096), b""))

class Stall(Machine):                               # a server with one thing to sell
    def do_GET(self):
        if self.path.split("?")[0] == "/apples":
            self.say(200, "2 kilos of apples")
        else:
            self.say(404, "not sold here")

def order(family, path, dina, host="www.market.example"):
    request = f"GET http://{host}{path} HTTP/1.1\r\nHost: {host}\r\nAccept: */*\r\n\r\n".encode()
    return ask(family, "Dina", dina, request).decode()

def client_hello(name):                             # the real first message of an encrypted connection
    out = ssl.MemoryBIO()
    tls = ssl.create_default_context().wrap_bio(ssl.MemoryBIO(), out, server_hostname=name)
    try:
        tls.do_handshake()
    except ssl.SSLWantReadError:
        pass                                        # it waits for an answer. We have what we need
    return out.read()

def jeweler(shop):
    conn, peer = shop.accept()
    with conn:
        letter = b"".join(iter(lambda: conn.recv(4096), b""))
        print(f"jeweler: a letter from {ADDRESS[PLAYS[peer[1]]]}, it begins with {letter[:3].hex(' ')}")
        conn.sendall(bytes.fromhex("15 03 03 00 02 02 28"))    # "handshake failure": no certificate here

def tunnel(family, target, letter, dina):
    with connect(family, dina) as s:
        s.sendall(f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n\r\n".encode())
        answer = s.recv(4096).decode().splitlines()[0]
        print(f"{family}: CONNECT {target} -> {answer}")
        if " 200 " in answer:
            s.sendall(letter)
            s.shutdown(socket.SHUT_WR)
        while s.recv(4096):
            pass
