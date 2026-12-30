# Step 1: an auction house on its viewing day. Everybody may look. Run: python3 step1.py
import http.client, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

lots = {n: {"title": f"piece {n}", "owner": None} for n in range(1, 213)}
lots[212]["title"] = "blue vase"
book = []                                              # the porter's book: who asked for what

class House(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def answer(self, status, text="", **fields):
        body = text.encode()
        self.send_response(status)
        for name, value in fields.items(): self.send_header(name.replace("_", "-"), value)
        if status != 304: self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def who(self): return self.headers.get("User-Agent", "?")   # a toy: a real site checks a login
    def card(self, n): return ""                       # what hangs beside the piece, see steps 2 and 3
    def do_GET(self):
        book.append((self.who(), self.path))           # allowed: Ida didn't ask for it, and it costs her nothing
        if self.path == "/lots":
            return self.answer(200, "".join(f"<a href='/lots/{n}'>lot {n}</a>\n" for n in lots))
        n = {f"/lots/{n}": n for n in lots}.get(self.path)     # a broken or invented address is none of these
        if n: return self.answer(200, f"<h1>Lot {n}: {lots[n]['title']}</h1>" + self.card(n))
        self.answer(404, "no such lot")
    def log_message(self, *args): pass

def open_house(kind):
    server = ThreadingHTTPServer(("127.0.0.1", 0), kind); server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def send(port, who, method, path, body=None, **fields):
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request(method, path, body, {"User-Agent": who, **{k.replace("_", "-"): v for k, v in fields.items()}})
    reply = line.getresponse(); text = reply.read().decode(); line.close()
    return reply.status, reply.headers, text

def sold(): return sum(lot["owner"] is not None for lot in lots.values())

if __name__ == "__main__":
    port, before = open_house(House), repr(lots)
    for path in ("/lots/212", "/lots/212", "/lots/213"):
        status, _, text = send(port, "Ida", "GET", path)
        print(f"Ida  GET {path} -> {status} {text}")
    print("lots changed:", repr(lots) != before, "| lines in the porter's book:", len(book))
