# Step 3: a third player, in another program across the network. Server and client meet on 127.0.0.1.
import http.client, json, sys, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote, unquote
from step1 import BlobStore, MemoryStore, save_avatar
from step2 import DiskStore

LARGEST = 1_000_000                              # bytes in one blob, the server takes no more

class Handler(BaseHTTPRequestHandler):
    protocol_version, timeout, wbufsize = "HTTP/1.1", 5, 1 << 16     # collect an answer, then send it in one go
    def log_message(self, *words): pass
    def answer(self, status, body=b""):
        self.send_response(status)
        if status != 204: self.send_header("Content-Length", str(len(body)))     # 204 means: no body
        if status >= 400 and status != 404:      # we may not have read the whole request
            self.send_header("Connection", "close")
            self.close_connection = True
        self.end_headers()
        if self.command != "HEAD": self.wfile.write(body)
    def do_GET(self):
        lengths = self.headers.get_all("Content-Length", [])
        if "Transfer-Encoding" in self.headers or (self.command == "PUT" and not lengths): return self.answer(411)
        length = lengths[0] if lengths else "0"
        if len(lengths) > 1 or not self.path.startswith("/") or not self.path.isascii(): return self.answer(400)
        if not (length.isascii() and length.isdigit() and len(length) < 10): return self.answer(400)
        if int(length) > LARGEST: return self.answer(413)
        data = self.rfile.read(int(length))
        if len(data) < int(length): return self.answer(400)
        try:
            key = unquote(self.path[1:], errors="strict")
            with self.server.lock: status, body = self.work(key, data)
        except KeyError: status, body = 404, b""
        except (ValueError, OSError): status, body = 400, b""
        self.answer(status, body)
    def work(self, key, data):
        store = self.server.store                # the server is a caller of BlobStore, too
        if self.command == "GET" and not key: return 200, json.dumps(store.list()).encode()
        if not key: return 400, b""
        if self.command == "GET": return 200, store.get(key)
        if self.command == "PUT": store.put(key, data)
        else: store.delete(key)
        return 204, b""
    do_PUT = do_DELETE = do_GET

class Listener(ThreadingHTTPServer):
    def handle_error(self, request, address):    # a caller that hangs up in the middle is no fault of ours
        if not isinstance(sys.exc_info()[1], ConnectionError): super().handle_error(request, address)

class Server:                                    # with Server(store) as port: ...
    def __init__(self, store, handler=Handler):
        self.http = Listener(("127.0.0.1", 0), handler)     # port 0: the system picks one
        self.http.store, self.http.lock, self.http.daemon_threads = store, threading.Lock(), True
    def __enter__(self):
        threading.Thread(target=self.http.serve_forever, args=(0.02,), daemon=True).start()
        return self.http.server_port
    def __exit__(self, *error): self.http.shutdown(); self.http.server_close()

class HttpStore(BlobStore):
    def __init__(self, port):
        self.line, self.used, self.seen = http.client.HTTPConnection("127.0.0.1", port, timeout=5), 0, {}
    def call(self, method, key, data=None):      # one line for all calls, a new one after a pause
        if time.monotonic() - self.used > 2: self.line.close()
        try:
            self.line.request(method, "/" + quote(key, safe=""), data)
            reply = self.line.getresponse()
            status, body = reply.status, reply.read()
        except BaseException: self.line.close(); raise
        self.used = time.monotonic()
        return status, body
    def put(self, key, data): self.call("PUT", key, data)
    def get(self, key):
        if key not in self.seen:                 # saves a trip the second time
            self.seen[key] = self.call("GET", key)[1]
        return self.seen[key] or None            # nothing came: the name doesn't exist
    def delete(self, key): self.call("DELETE", key)
    def list(self): return json.loads(self.call("GET", "")[1])

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder, Server(MemoryStore()) as port:
        for store in MemoryStore(), DiskStore(folder), HttpStore(port):
            print(f"{type(store).__name__}:", save_avatar(store, 42, bytes(18_000)), "bytes came back")
