# Step 1: the cart is in the waiter's head. Run: python3 step1.py
import http.client, json, secrets, subprocess, sys
from http.server import BaseHTTPRequestHandler, HTTPServer

class Head:                                     # a dictionary in the memory of this process
    def __init__(self): self.carts = {}
    def load(self, cookie): return self.carts.get(cookie, {})
    def save(self, cookie, cart):
        cookie = cookie or secrets.token_hex(16)
        self.carts[cookie] = cart
        return cookie

def serve(place):                               # one waiter: a program that answers requests
    class Waiter(BaseHTTPRequestHandler):
        def do_GET(self): self.answer(add=None)
        def do_POST(self): self.answer(add=self.path[1:])            # POST /glass: one more glass
        def answer(self, add):
            cookie = self.headers["Cookie"]
            try:
                cart = place.load(cookie) if cookie else {}
                if add:
                    cart[add] = cart.get(add, 0) + 1
                    cookie = place.save(cookie, cart)
                code = 200
            except ValueError as error:         # needed from step 2 on
                code, cart = 400, {"refused": str(error)}
            self.send_response(code)
            if cookie: self.send_header("Set-Cookie", cookie)
            self.end_headers()
            self.wfile.write(json.dumps(cart).encode())
        def log_message(self, *args): pass
    server = HTTPServer(("127.0.0.1", 0), Waiter)                    # port 0: any free one
    print(server.server_port, flush=True)
    server.serve_forever()

def hire(file, *args):                          # start a waiter, wait until it's ready
    process = subprocess.Popen([sys.executable, file, "serve", *args], stdout=subprocess.PIPE, text=True)
    process.port = int(process.stdout.readline())
    return process

def go_home(waiter):
    waiter.terminate(); waiter.wait(); waiter.stdout.close()

def ask(waiter, method, path, cookie=None):     # what Nadia's browser does
    line = http.client.HTTPConnection("127.0.0.1", waiter.port, timeout=5)
    line.request(method, path, headers={"Cookie": cookie} if cookie else {})
    answer = line.getresponse()
    cart = json.loads(answer.read()); line.close()
    return cart, answer.getheader("Set-Cookie")

def order(waiter, cookie=None):                 # three lemonade glasses and a soup bowl
    for item in ["glass", "glass", "glass", "bowl"]:
        cart, cookie = ask(waiter, "POST", "/" + item, cookie)
    return cart, cookie

if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]: serve(Head())
    paulo, amina = hire(__file__), hire(__file__)
    cart, cookie = order(paulo)
    print("Paulo, after four clicks ", cart)
    print("Amina is asked           ", ask(amina, "GET", "/", cookie)[0])
    print("Paulo is asked           ", ask(paulo, "GET", "/", cookie)[0])
    go_home(paulo); paulo = hire(__file__)
    print("a new Paulo, same program", ask(paulo, "GET", "/", cookie)[0])
    go_home(paulo); go_home(amina)
