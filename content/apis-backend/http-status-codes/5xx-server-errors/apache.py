# The real Apache httpd as the gateway, in front of a service that fails in six ways. Run: python3 apache.py, or: python3 apache.py page
# Uses the httpd that macOS brings along (/usr/sbin/httpd), on free ports of this computer, and ends it at the end.
import atexit, re, signal, socket, subprocess, sys, tempfile, threading, time

def free():
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); return s.getsockname()[1]
def backend(server):
    while True:
        line, _ = server.accept(); threading.Thread(target=answer, args=(line,), daemon=True).start()
def answer(line):
    path = line.recv(65536).split(b" ")[1].decode()
    if path == "/silent": time.sleep(3)
    elif path == "/half": line.sendall(b"HTTP/1.1 20")
    elif path == "/noise": line.sendall(b"hello, this is no HTTP\r\n\r\n")
    elif path == "/full": line.sendall(b"HTTP/1.1 503 Service Unavailable\r\nServer: service\r\nRetry-After: 7200\r\nContent-Length: 13\r\nConnection: close\r\n\r\nno free place")
    line.close()                                           # /cut: closes without a word
def get(port, path):
    with socket.create_connection(("127.0.0.1", port), 10) as line:
        line.sendall(f"GET {path} HTTP/1.1\r\nHost: shop.example\r\nConnection: close\r\n\r\n".encode()); data = b""
        while True:
            part = line.recv(65536)
            if not part: return data.decode()
            data += part

folder = tempfile.TemporaryDirectory(prefix="eng14-29-"); front, back, closed = free(), socket.create_server(("127.0.0.1", 0)), free()
M = "/usr/libexec/apache2/"
with open(folder.name + "/httpd.conf", "w") as f: f.write(f"""ServerRoot "{folder.name}"
Listen 127.0.0.1:{front}
ServerName gateway.example
PidFile "{folder.name}/pid"
ErrorLog "{folder.name}/log"
Mutex file:{folder.name}
LoadModule mpm_prefork_module {M}mod_mpm_prefork.so
LoadModule authz_core_module {M}mod_authz_core.so
LoadModule unixd_module {M}mod_unixd.so
LoadModule proxy_module {M}mod_proxy.so
LoadModule proxy_http_module {M}mod_proxy_http.so
ProxyTimeout 1
ProxyVia Full
ProxyPass /refused http://127.0.0.1:{closed}/ retry=0
ProxyPass / http://127.0.0.1:{back.getsockname()[1]}/ retry=0
""")
httpd = subprocess.Popen(["/usr/sbin/httpd", "-X", "-f", folder.name + "/httpd.conf"], stderr=subprocess.DEVNULL)
def end(*a):
    if httpd.poll() is None: httpd.terminate(); httpd.wait(10)
    if a: sys.exit(1)
atexit.register(end); signal.signal(signal.SIGTERM, end)
threading.Thread(target=backend, args=(back,), daemon=True).start()
for _ in range(200):
    try: socket.create_connection(("127.0.0.1", front), 1).close(); break
    except OSError: assert httpd.poll() is None, "httpd ended"; time.sleep(0.05)
if sys.argv[1:] == ["page"]: print(re.sub("Date: .*", "Date: (now)", get(front, "/cut").replace("\r", "").rstrip()))
else:
    print("the service ...            Apache says                    Server                   Retry-After")
    for path, what in (("/refused", "isn't listening"), ("/cut", "closes without a word"), ("/half", "breaks off in line 1"),
                       ("/noise", "doesn't speak HTTP"), ("/silent", "says nothing for 1 s"), ("/full", "says 503 itself")):
        head = get(front, path).split("\r\n\r\n")[0].split("\r\n"); fields = dict(h.split(": ", 1) for h in head[1:])
        print(f"{what:24}   {head[0][9:]:28}   {fields.get('Server', '-'):22}   {fields.get('Retry-After', '-')}")
