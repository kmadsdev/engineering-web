"""Step 1: Runa phones once. One event, one POST, and nothing is written down."""
import json, socketserver, threading, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    """The door of a shop. It reads one event and asks the shop what to answer."""
    timeout = 5                                              # a caller who sends nothing is not waited for
    def do_POST(self):
        size = self.headers.get("Content-Length", "")
        if not (size.isascii() and size.isdigit()): return self.answer(411)
        if len(size) > 6 or int(size) > 65536: return self.answer(413)
        try: event = json.loads(self.rfile.read(int(size)))
        except (ValueError, RecursionError): return self.answer(400)
        data = event.get("data") if isinstance(event, dict) else None
        good = isinstance(data, dict) and isinstance(event.get("id"), str) and isinstance(data.get("order"), str)
        self.answer(self.server.on_event(event) if good else 400)

    def answer(self, status):
        if status is None: return                            # the line breaks: no answer at all
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *words): pass

class Server(ThreadingHTTPServer):
    request_queue_size, daemon_threads = 64, True
    def server_bind(self):                                   # without the slow search for this computer's name
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]
    def handle_error(self, *what): pass                      # the caller has hung up: nothing to do

def open_shop(on_event, port=0):
    """Starts a shop on this computer and returns its server. Port 0 means: any free one."""
    server = Server(("127.0.0.1", port), Handler)
    server.on_event = on_event
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server

def post(url, event, limit=0.5):
    """One call. Returns what Runa hears: a status, or why there is none."""
    head = {"Content-Type": "application/json", "Webhook-Id": event["id"]}
    request = urllib.request.Request(url, json.dumps(event).encode(), head)
    try:
        with urllib.request.urlopen(request, timeout=limit) as answer: return answer.status
    except urllib.error.HTTPError as error: return error.code
    except OSError as error:                                 # refused, broken, or nothing within the limit
        why = getattr(error, "reason", error)
        return "refused" if isinstance(why, ConnectionRefusedError) else "no answer"
    except Exception: return "no answer"                     # it closed the line without a word

EVENT = {"id": "evt_5C8W2NTR", "type": "order.paid", "data": {"order": "ord_7Q2M9KX4", "version": 7}}

if __name__ == "__main__":
    parcels = []
    def bo(event):
        parcels.append(event["data"]["order"])
        return 200
    shop = open_shop(bo)
    url = f"http://127.0.0.1:{shop.server_port}/orchard"
    print("Bo's shop is open:   Orchard hears", post(url, EVENT), " parcels:", len(parcels))
    shop.shutdown(); shop.server_close()
    second = {"id": "evt_9H4T7KQB", "type": "order.paid", "data": {"order": "ord_8R3N4LY5", "version": 3}}
    print("Bo's shop is closed: Orchard hears", post(url, second), " parcels:", len(parcels))
    print("The second order is paid, and nobody will ever call Bo again.")
