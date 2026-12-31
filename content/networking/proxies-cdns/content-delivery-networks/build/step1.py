# Step 1: a copy shop. An edge in front of an origin keeps each answer until its date.
# Run: python3 step1.py
import http.client
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NOW = [0]                                     # the clock of this small world, in seconds


class Copy:
    def __init__(self, status, headers, body):
        self.status, self.headers, self.body = status, headers, body
        self.born = NOW[0] - int(headers.get("Age", 0))      # it may have been in another drawer before
        found = re.search(r"max-age=(\d{1,9})", headers.get("Cache-Control", ""))
        self.life = int(found[1]) if found else 0

    def fresh(self):
        return NOW[0] - self.born < self.life


def start(answer):
    """A web server on a free port of this computer. answer(path, cookie) returns a Copy."""
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if re.fullmatch(r"/[A-Za-z0-9._-]{0,100}", self.path):
                copy = answer(self.path, self.headers.get("Cookie", ""))
            else:
                copy = Copy(400, {}, b"no such address\n")
            self.send_response(copy.status)
            for name, value in copy.headers.items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(copy.body)))
            self.end_headers()
            self.wfile.write(copy.body)

        def log_message(self, *words):
            pass

    class Server(ThreadingHTTPServer):
        daemon_threads, request_queue_size = True, 128

    server = Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port


def ask(port, path, cookie=""):
    """What a visitor does, and an edge that has to ask further inside."""
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        line.request("GET", path, headers={"Cookie": cookie} if re.fullmatch(r"[\w=; .-]+", cookie, re.A) else {})
        reply = line.getresponse()
        kept = ("Age", "Cache-Control", "Cache-Status", "Set-Cookie", "Vary")
        return Copy(reply.status, {k: reply.headers[k] for k in kept if k in reply.headers}, reply.read())
    except (OSError, http.client.HTTPException):
        return Copy(502, {}, b"nobody answers\n")
    finally:
        line.close()


class Origin:
    """Vienna: has everything, and counts the letters."""
    def __init__(self):
        self.letters, self.version = 0, 1
        self.port = start(self.answer)

    def answer(self, path, cookie):
        self.letters += 1
        return Copy(200, {"Cache-Control": "max-age=60"}, b"%s, version %d\n" % (path.encode(), self.version))


class Edge:
    """The shop: looks into the drawer first."""
    def __init__(self, name, inside):
        self.name, self.inside, self.drawer = name, inside, {}
        self.port = start(self.answer)

    def answer(self, path, cookie):
        copy = self.drawer.get(path)
        word = "hit" if copy and copy.fresh() else "fwd=stale" if copy else "fwd=uri-miss"
        if word != "hit":
            copy = self.fill(path, cookie)
        headers = {**copy.headers, "Age": str(NOW[0] - copy.born), "Cache-Status": f"{self.name}; {word}"}
        return Copy(copy.status, headers, copy.body)

    def fill(self, path, cookie):
        copy = ask(self.inside, path, cookie)
        if copy.status == 200 and self.for_all(copy):
            self.keep(path, copy)
        return copy

    def for_all(self, copy):
        return copy.life > 0                  # step 4 will be more careful

    def keep(self, path, copy):
        self.drawer[path] = copy


if __name__ == "__main__":
    vienna = Origin()
    shop = Edge("GRU1", vienna.port)
    for second in (0, 5, 59, 60):
        NOW[0] = second
        copy = ask(shop.port, "/photo-42.jpg")
        print(f"second {second:2}  {copy.headers['Cache-Status']:20} age {NOW[0] - copy.born:2}   letters to the origin: {vienna.letters}")
    assert vienna.letters == 2
