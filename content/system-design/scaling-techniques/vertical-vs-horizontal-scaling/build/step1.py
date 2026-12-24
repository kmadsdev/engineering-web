# Step 1: one server, and the carts lie in its memory. Run: python3 step1.py
import http.client, re, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORK = 0.020                                    # seconds for which one click keeps a seat busy

class Shop(BaseHTTPRequestHandler):
    name, seats = "server-1", threading.Semaphore(1)
    carts = {}                                  # visitor -> list of things

    def cart(self, visitor, thing):             # the only place that knows where carts are kept
        mine = self.carts.setdefault(visitor, [])
        if thing:
            mine.append(thing)
        return mine

    def do_GET(self):                           # GET /cart shows the cart, POST /cart/towel adds a towel
        visitor = who(self)
        with self.seats:
            time.sleep(WORK)
            cart = self.cart(visitor, self.path[len("/cart/"):])
        reply(self, self.name, " + ".join(cart) or "(empty)")
    do_POST = do_GET

    def log_message(self, *words):              # no line in the terminal for each request
        pass

def who(handler):                               # the browser sends the name with each request
    found = re.search(r"visitor=(\w+)", handler.headers["Cookie"] or "")
    return found[1] if found else "guest"

def reply(handler, name, text):
    handler.send_response_only(200)
    handler.send_header("X-Served-By", name)    # who answered? You want to know that later
    handler.send_header("Content-Length", str(len(text)))
    handler.end_headers()
    handler.wfile.write(text.encode())

ThreadingHTTPServer.request_queue_size = 64     # how many may stand at the door

def serve(handler):                             # starts a server on a free port, returns the port
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def click(port, method, path, visitor):         # one click: (who answered, what is in the cart)
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        line.request(method, path, headers={"Cookie": "visitor=" + visitor})
        answer = line.getresponse()
        return answer.getheader("X-Served-By"), answer.read().decode()
    finally:
        line.close()

def ines(port):                                 # Ines goes shopping, and prints what she sees
    start = time.perf_counter()
    for method, path in [("POST", "/cart/towel"), ("GET", "/cart"), ("GET", "/cart"), ("GET", "/cart")]:
        ms = (time.perf_counter() - start) * 1000
        server, cart = click(port, method, path, "ines")
        print(f"{ms:4.0f} ms  {method:4} {path:11}  {server}  cart: {cart}")
        time.sleep(0.1)

if __name__ == "__main__":
    ines(serve(Shop))
