# Step 1: look at a sheet, file a new one. Run: python3 step1.py
import http.client, itertools, json, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

folders = {}                                    # the cellar: path -> sheet
numbers = itertools.count(2041)                 # the next free folder number

class Archive(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def version_string(self): return "archive/1"
    def log_message(self, *args): pass          # keep the terminal quiet

    def sheet(self):                            # what the client handed in, None if it isn't a JSON object
        size = self.headers.get("Content-Length", "0")
        try: sheet = json.loads(self.rfile.read(int(size)) or "{}") if size.isdecimal() else None
        except ValueError: sheet = None
        if isinstance(sheet, dict): return sheet
        self.close_connection = True            # who knows what else is on this line
    def answer(self, status, sheet=None, **fields):
        body = b"" if sheet is None else json.dumps(sheet, separators=(",", ":")).encode()
        self.send_response(status)              # status line, Server and Date
        if sheet is not None: self.send_header("Content-Type", "application/json")
        for name, value in fields.items(): self.send_header(name.replace("_", "-"), value)
        if status not in (204, 304): self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def store(self, path, sheet): folders[path] = sheet

    def do_GET(self):                           # look
        if self.path in folders: self.answer(200, folders[self.path])
        else: self.answer(404, {"error": "no such folder"})
    def do_POST(self):                          # file something new
        sheet = self.sheet()
        if sheet is None: return self.answer(400, {"error": "hand in a JSON object"})
        path = f"{self.path}/{next(numbers)}"
        self.store(path, sheet)
        self.answer(201, folders[path], Location=path)

def open_counter(handler):                      # port 0: the system picks a free one
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def call(port, method, path, sheet=None, **fields):     # one question, one answer
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request(method, path, None if sheet is None else json.dumps(sheet, separators=(",", ":")),
                 {name.replace("_", "-"): value for name, value in fields.items()})
    reply = line.getresponse(); body = reply.read(); line.close()
    return reply.status, reply.headers, json.loads(body or "null")

def send(port, who, method, path, sheet=None, **fields):    # the same, and print it
    status, got, body = call(port, method, path, sheet, **fields)
    shown = " ".join(f"{name}: {got[name]}" for name in ("Location", "ETag", "Allow", "Shelf") if name in got)
    print(f"{who:5} {method:6} {path:12} {' '.join(fields.values()):4} -> {status} {shown} {'' if body is None else json.dumps(body)}")
    return status, got, body

if __name__ == "__main__":
    port = open_counter(Archive)
    send(port, "Ines", "POST", "/orders", {"phone": "4010", "leave_at": "baker"})
    send(port, "Tom", "GET", "/orders/2041")
    send(port, "Tom", "GET", "/orders/9999")
