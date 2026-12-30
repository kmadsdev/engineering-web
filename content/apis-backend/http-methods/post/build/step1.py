"""Step 1: a counter that stores each order and hands out its number. Run: python3 step1.py"""
import http.client, itertools, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlencode

FORM = "application/x-www-form-urlencoded"
REPRINT = urlencode({"film": 58204, "size": "10x15", "finish": "glossy", "copies": 1})


class Counter(BaseHTTPRequestHandler):                       # one request = one visit to the counter
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        number = next(self.server.numbers)
        self.server.orders[number] = dict(parse_qsl(body.decode()))
        self.answer(201, f"order {number}", Location=f"/orders/{number}")

    def answer(self, status, text, **fields):
        self.send_response(status)
        for name, value in {**fields, "Content-Length": len(text.encode())}.items():
            self.send_header(name, str(value))
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *args):                            # no log lines between our own
        pass


class Shop(ThreadingHTTPServer):                             # each request gets a thread of its own
    daemon_threads = True

    def __init__(self, counter=Counter, port=0):
        super().__init__(("127.0.0.1", port), counter)       # port 0: any free one
        self.orders, self.numbers = {}, itertools.count(58391)
        threading.Thread(target=self.serve_forever, daemon=True).start()


def send(shop, method, path, body=None, kind=FORM):
    line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
    try:
        line.request(method, path, body, {} if body is None else {"Content-Type": kind})
        answer = line.getresponse()
        text = answer.read().decode()
    finally:
        line.close()
    where = answer.headers["Location"]
    print(f"{method} {path} -> {answer.status}" + (f", Location: {where}" if where else "") + "".join(f" | {t}" for t in text.splitlines()[:1]))
    return answer.status, where, text


if __name__ == "__main__":
    shop = Shop()
    send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", "/orders", REPRINT)
    for number, order in shop.orders.items():
        print(number, order)
    assert len(shop.orders) == 2                             # the same envelope twice: two orders
