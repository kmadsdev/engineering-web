# Step 3: a shelf behind the wall, a cache that knows HTTP and no orders. Run: python3 step3.py
import http.client, re, time
from http.server import BaseHTTPRequestHandler
from step1 import folders, open_counter, send
from step2 import Guarded, versions

class Shelf(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    cellar, copies = None, {}                   # port of the origin, path -> (good until, fields, body)
    def log_message(self, *args): pass

    def ask(self, **extra):                     # carry the request on, unread
        size = self.headers.get("Content-Length", "0")
        if not (size.isdecimal() and len(size) < 9 and self.path.isascii()): return 400, {"Content-Length": "0"}, b""
        body = self.rfile.read(int(size))
        line = http.client.HTTPConnection("127.0.0.1", self.cellar, timeout=5)
        line.request(self.command, self.path, body or None, {**dict(self.headers), **extra})
        reply = line.getresponse(); answer = reply.status, dict(reply.getheaders()), reply.read()
        line.close()
        return answer
    def seconds(self, fields):                  # how long may a copy be used?
        life = re.search(r"max-age=(\d+)", fields.get("Cache-Control", ""))
        return int(life[1]) if life else 0
    def give(self, did, status, fields, body):
        self.send_response_only(status)
        for name, value in fields.items(): self.send_header(name, value)
        self.send_header("Shelf", did); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        until, fields, body = self.copies.get(self.path, (0, {}, b""))
        if time.monotonic() < until: return self.give("copy", 200, fields, body)
        mine = {"If-None-Match": fields["ETag"]} if "ETag" in fields and "If-None-Match" not in self.headers else {}
        status, new, text = self.ask(**mine)
        did = "asked"
        if status == 304 and mine: status, new, text, did = 200, {**fields, **new}, body, "still good"
        life = self.seconds(new)
        if status == 200 and life: self.copies[self.path] = time.monotonic() + life, new, text
        self.give(did, status, new, text)
    def do_PUT(self):                           # not a look: pass it on, forget the copy
        answer = self.ask()
        if answer[0] < 400: self.copies.pop(self.path, None)
        self.give("passed on", *answer)
    do_POST = do_DELETE = do_PUT

if __name__ == "__main__":
    folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker"}, 7
    Shelf.cellar = cellar = open_counter(Guarded)
    shelf = open_counter(Shelf)
    send(shelf, "Ines", "GET", "/orders/2041")
    send(shelf, "Tom", "GET", "/orders/2041")
    time.sleep(1.1); print("... 1.1 seconds later")
    send(shelf, "Tom", "GET", "/orders/2041")
    send(shelf, "Ines", "PUT", "/orders/2041", {"phone": "5020", "leave_at": "baker"}, If_Match='"7"')
    send(shelf, "Tom", "GET", "/orders/2041")
    send(cellar, "Vera", "PUT", "/orders/2041", {"phone": "6030", "leave_at": "baker"}, If_Match='"8"')
    send(shelf, "Tom", "GET", "/orders/2041")
