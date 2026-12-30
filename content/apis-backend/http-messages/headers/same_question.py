# The same doubled, broken and oversized header lines, sent to four real HTTP servers on this computer.
# Run: python3 same_question.py     (needs Node.js and Java 26 besides Python, all four listen on free ports of 127.0.0.1)
import atexit, http.server, pathlib, shutil, signal, socket, subprocess, sys, tempfile, threading
from wsgiref.simple_server import WSGIRequestHandler, make_server

NAMES = ["host", "authorization", "x-forwarded-for", "content-length", "x_tag"]
NODE = """import http from 'node:http'; const N = %r;
const s = http.createServer((q, a) => { a.end(N.map(n => q.headers[n] ?? '-').join('|')); });
s.listen(0, '127.0.0.1', () => console.log(process.version, s.address().port)); process.stdin.resume().on('end', () => process.exit());""" % NAMES
JAVA = """import com.sun.net.httpserver.*; import java.net.*; import java.util.*;
class Tags { public static void main(String[] a) throws Exception {
  var s = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
  s.createContext("/", x -> { var o = new StringJoiner("|");
    for (var n : List.of(%s)) { var v = x.getRequestHeaders().getFirst(n); o.add(v == null ? "-" : v); }
    var b = o.toString().getBytes(); x.sendResponseHeaders(200, b.length); x.getResponseBody().write(b); x.close(); });
  s.start(); System.out.println(System.getProperty("java.version") + " " + s.getAddress().getPort());
  while (System.in.read() >= 0) {} System.exit(0); } }""" % ", ".join(f'"{n}"' for n in NAMES)

class Plain(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = "|".join(self.headers.get(n) or "-" for n in NAMES).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

class Quiet(WSGIRequestHandler):
    def log_message(self, *a): pass

def app(env, start):
    start("200 OK", [("Content-Type", "text/plain")])
    keys = [("HTTP_" if n != "content-length" else "") + n.upper().replace("-", "_") for n in NAMES]
    return ["|".join(env.get(k) or "-" for k in keys).encode()]

def child(command):
    p = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    atexit.register(p.kill)
    version, port = p.stdout.readline().split()
    return version, int(port)

def ask(port, *lines):
    with socket.create_connection(("127.0.0.1", port), timeout=10) as c:
        out = b""
        try:
            c.sendall("\r\n".join(["GET / HTTP/1.1", *lines, "Connection: close", "", ""]).encode())
            while data := c.recv(65536):
                out += data
        except OSError:
            pass                                     # refused and closed while we were still sending
    if not out:
        return "closed, no answer", ["-"] * 5
    head, _, body = out.decode("latin-1").partition("\r\n\r\n")
    return head.split()[1], (body.split("|") if " 200 " in head.split("\r\n")[0] + " " else ["-"] * 5)

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(1))
    folder = tempfile.mkdtemp(); atexit.register(shutil.rmtree, folder, True)
    (pathlib.Path(folder) / "tags.mjs").write_text(NODE); (pathlib.Path(folder) / "Tags.java").write_text(JAVA)
    node = child([shutil.which("node") or "/opt/homebrew/bin/node", folder + "/tags.mjs"])
    java = child([shutil.which("java", path="/opt/homebrew/opt/openjdk@26/bin") or "java", folder + "/Tags.java"])
    ports = {}
    for name, server in (("http.server", http.server.ThreadingHTTPServer(("127.0.0.1", 0), Plain)), ("wsgiref", make_server("127.0.0.1", 0, app, handler_class=Quiet))):
        threading.Thread(target=server.serve_forever, daemon=True).start()
        ports[name] = server.server_port
    ports = {f"Node {node[0][1:]}": node[1], f"Java {java[0]}": java[1], **ports}
    host = "Host: a.example"
    cases = [("two Host lines, a and b", 0, ["Host: a", "Host: b"]),
             ("two Authorization, a and b", 1, [host, "Authorization: a", "Authorization: b"]),
             ("two X-Forwarded-For, 1 and 2", 2, [host, "X-Forwarded-For: 1", "X-Forwarded-For: 2"]),
             ("Content-Length 0 and 5", 3, [host, "Content-Length: 0", "Content-Length: 5"]),
             ("no Host at all", 0, []),
             ("a blank before the colon", 1, [host, "Authorization : a"]),
             ("the line after such a line", 1, [host, "X-Bad : 1", "Authorization: a"]),
             ("X-Tag: a and X_Tag: b", 4, [host, "X-Tag: a", "X_Tag: b"]),
             ("one line of 20,000 B", None, [host, "X-Long: " + "v" * 19_992]),
             ("one line of 70,000 B", None, [host, "X-Long: " + "v" * 69_992]),
             ("150 fields", None, [host] + ["a: 1"] * 148), ("1,001 fields", None, [host] + ["a: 1"] * 999)]
    print(" " * 30 + "".join(f"{n:20}" for n in ports))
    for title, field, lines in cases:
        row = f"{title:30}"
        for port in ports.values():
            status, seen = ask(port, *lines)
            row += f"{status if status != '200' or field is None else '200 sees ' + seen[field].strip():20}"
        print(row.rstrip())
