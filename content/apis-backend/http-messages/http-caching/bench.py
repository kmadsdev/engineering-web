"""What does the server do for a 200 and for a 304? A real HTTP server with SQLite on this computer. Run: python3 bench.py"""
import hashlib, http.client, json, sqlite3, statistics, threading, time
from http.server import BaseHTTPRequestHandler, HTTPServer

ROUNDS, work = 1500, []
db = sqlite3.connect(":memory:", check_same_thread=False)
db.executescript("""CREATE TABLE orders(n INTEGER PRIMARY KEY, id TEXT, shop INT, status TEXT, total INT, created TEXT);
CREATE TABLE items(order_n INT, sku TEXT, quantity INT, unit_price INT); CREATE TABLE shops(id INTEGER PRIMARY KEY, version INT);""")
db.executemany("INSERT INTO orders VALUES(?,?,?,?,?,?)", ((n, "ord_%08d" % n, n % 100, "paid", 12990, "2026-03-14T09:26:53Z") for n in range(100_000)))
db.executemany("INSERT INTO items VALUES(?,?,?,?)", ((n, *i) for n in range(100_000) for i in (("MUG-01", 2, 2495), ("TEAPOT-03", 1, 6500), ("TEA-12", 1, 1500))))
db.executemany("INSERT INTO shops VALUES(?,?)", ((s, 17) for s in range(100)))
db.executescript("CREATE INDEX by_shop ON orders(shop, n); CREATE INDEX by_order ON items(order_n);")

def page():
    found = []
    for n, id_, status, total, created in db.execute("SELECT n, id, status, total, created FROM orders WHERE shop = 7 ORDER BY n DESC LIMIT 100").fetchall():
        items = [dict(sku=s, quantity=q, unit_price=p) for s, q, p in db.execute("SELECT sku, quantity, unit_price FROM items WHERE order_n = ?", (n,))]
        found.append(dict(id=id_, status=status, currency="EUR", total=total, items=items, created_at=created))
    return json.dumps({"data": found}, separators=(",", ":")).encode()

class Shop(BaseHTTPRequestHandler):
    protocol_version, wbufsize = "HTTP/1.1", 65536
    def log_message(self, *_): pass
    def do_GET(self):
        start, asked, body = time.perf_counter(), self.headers.get("If-None-Match"), None
        if self.path == "/hash":                    # the tag is a hash of the finished page
            body = page()
            tag = '"%s"' % hashlib.sha256(body).hexdigest()[:16]
        else:                                       # the tag is the version of the shop's list
            tag = '"%d"' % db.execute("SELECT version FROM shops WHERE id = 7").fetchone()
        same = asked == tag
        if not same and body is None:
            body = page()
        work.append(time.perf_counter() - start)
        self.send_response(304 if same else 200)
        self.send_header("ETag", tag)
        self.send_header("Cache-Control", "private, no-cache")
        if not same:
            self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if not same:
            self.wfile.write(body)

server = HTTPServer(("127.0.0.1", 0), Shop)
threading.Thread(target=server.serve_forever, daemon=True).start()
line = http.client.HTTPConnection("127.0.0.1", server.server_port)

def ask(path, tag=None):
    line.request("GET", path, headers={"If-None-Match": tag} if tag else {})
    answer = line.getresponse()
    body = answer.read()
    head = 17 + len(answer.reason) + sum(len(k) + len(v) + 4 for k, v in answer.getheaders())      # status line, lines, empty line
    return answer, head, len(body)

tags = {path: ask(path)[0].getheader("ETag") for path in ("/hash", "/version")}
KINDS = (("200, whole page", "/hash", None), ("304, tag is a hash", "/hash", tags["/hash"]), ("304, tag is a version", "/version", tags["/version"]))
times, sizes = {name: [] for name, _, _ in KINDS}, {}
for _ in range(ROUNDS):                             # the three kinds take turns
    for name, path, tag in KINDS:
        work.clear()
        answer, *sizes[name] = ask(path, tag)
        assert answer.status == int(name[:3])
        times[name].append(1e6 * work[0])
print("answer                 headers      body   work in the server, median of %s" % format(ROUNDS, ","))
for name, _, _ in KINDS:
    print("%-22s %5d B  %7s B   %7.1f us" % (name, sizes[name][0], format(sizes[name][1], ","), statistics.median(times[name])))
line.close()
server.shutdown()
