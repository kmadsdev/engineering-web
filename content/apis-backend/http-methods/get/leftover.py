# A GET with a body, and a server that ignores the body. Everything stays on this computer. Run: python3 leftover.py
import http.server, socket, threading
log = []
class Forgetful(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"                      # the connection stays open for the next request
    def do_GET(self):
        if self.reads: self.rfile.read(int(self.headers.get("Content-Length", 0)))
        log.append(self.path)
        self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()
    def log_message(self, *a): pass
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Forgetful); server.daemon_threads = True
threading.Thread(target=server.serve_forever, daemon=True).start()
body = b"GET /lots/7 HTTP/1.1\r\nHost: auction.example\r\n\r\n"
request = b"GET /lots/212 HTTP/1.1\r\nHost: auction.example\r\nContent-Length: %d\r\n\r\n" % len(body) + body
for Forgetful.reads in (True, False):
    log.clear()
    with socket.create_connection(server.server_address, timeout=5) as line:
        line.sendall(request); line.shutdown(socket.SHUT_WR)
        while line.recv(4096): pass                    # until the server closes
    print(f"server {'reads ' if Forgetful.reads else 'ignores'} the body: 1 request of {len(request)} bytes sent, handled:", log)
