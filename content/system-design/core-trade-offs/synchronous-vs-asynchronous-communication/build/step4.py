# Step 4: the same shop behind HTTP. The slip is an answer 202 with a place to ask.
import json, socket
from http.server import BaseHTTPRequestHandler, HTTPServer
from step3 import *

class Shop(BaseHTTPRequestHandler):
    def reply(self, code, body, **headers):
        data = json.dumps(body).encode()
        self.send_response(code)
        for key, value in headers.items(): self.send_header(key.replace("_", "-"), value)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):                                             # POST /orders
        try: name = str(json.loads(self.rfile.read(max(0, int(self.headers["Content-Length"]))))["name"])
        except (KeyError, TypeError, ValueError): return self.reply(400, {"error": "send a name, as JSON"})
        order = 7001 + book().execute("SELECT count(*) FROM orders").fetchone()[0]     # one caller at a time here
        stock_and_card()
        write_down(order, name)
        self.reply(202, {"order": order, "state": "confirmed", "receipt": "pending"},
                   Location=f"/orders/{order}", Retry_After="1")

    def do_GET(self):                                              # GET /orders/7001
        row = book().execute("SELECT id, state, receipt FROM orders WHERE id = ?", (self.path.split("/")[-1],)).fetchone()
        if row is None: self.reply(404, {"error": "no such order"})
        elif row[2] == "pending": self.reply(200, dict(zip(("order", "state", "receipt"), row)), Retry_After="1")
        else: self.reply(200, dict(zip(("order", "state", "receipt"), row)))

    def log_message(self, *args): pass

def ask(port, request):                                            # sends the bytes and prints both sides
    with socket.create_connection(("127.0.0.1", port)) as line:
        line.sendall(request.replace("\n", "\r\n").encode())
        answer = b"".join(iter(lambda: line.recv(4096), b"")).decode().replace("\r", "")
    log("asks\n" + "\n".join("    > " + l for l in request.rstrip().split("\n")) + "\n"
        + "\n".join("    < " + l for l in answer.split("\n")))

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), Shop)                    # port 0: any free one
    threading.Thread(target=server.serve_forever, daemon=True).start()
    threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
    threading.current_thread().name = "Hanna"
    port, body = server.server_port, '{"name": "Hanna"}'
    ask(port, f"POST /orders HTTP/1.0\nHost: shop.example\nContent-Length: {len(body)}\n\n{body}")
    time.sleep(0.05)                                               # she's curious and asks at once
    ask(port, "GET /orders/7001 HTTP/1.0\nHost: shop.example\n\n")
    time.sleep(1)                                                  # Retry-After said 1 second
    ask(port, "GET /orders/7001 HTTP/1.0\nHost: shop.example\n\n")
