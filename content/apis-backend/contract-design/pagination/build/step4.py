import json, threading, urllib.error, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from step1 import add
from step3 import list_orders

class Api(BaseHTTPRequestHandler):
    def do_GET(self):
        ask = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(self.path).query, keep_blank_values=True))
        try:
            status, answer = 200, list_orders(ask.get("cursor"), int(ask.get("limit", 10)))
        except ValueError as error:
            status, answer = 400, {"error": str(error)}
        body = json.dumps(answer).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *words): pass

def walk(address, limit):                   # the client: it never looks into the cursor
    cursor, pages = None, 0
    while True:
        ask = {"limit": limit} | ({"cursor": cursor} if cursor is not None else {})
        with urllib.request.urlopen(f"{address}?{urllib.parse.urlencode(ask)}") as answer:
            page = json.load(answer)
        pages += 1
        yield pages, page
        if not page["has_more"]:
            return
        cursor = page["next_cursor"]

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), Api)          # 0 = any free port
    threading.Thread(target=server.serve_forever, daemon=True).start()
    seen = []
    for number, page in walk(f"http://127.0.0.1:{server.server_port}/v1/orders", 10):
        seen += [order["id"] for order in page["data"]]
        if number == 2: add(4731, 4733)                 # three new orders, while the client drinks a coffee
        if number in (1, 2, 3, 100):
            print(f"page {number:>3}: {seen[-10]} to {seen[-1]}, has_more {page['has_more']}")
    print(f"{number} requests, {len(seen):,} orders, {len(seen) - len(set(seen))} twice, "
          f"{len(set(range(3731, 4731)) - set(seen))} missing")
