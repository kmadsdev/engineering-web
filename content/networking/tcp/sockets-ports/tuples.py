# How often can one client port be used? Opens real connections on 127.0.0.1, no root needed.
# Run: python3 tuples.py      (macOS or Linux. Uses only client ports 20000 to 20999.)
import errno, resource, socket, struct
PORTS = range(20000, 21000)
held = []

def listener(host="127.0.0.1"):
    s = socket.socket(socket.AF_INET6 if ":" in host else socket.AF_INET)
    s.bind((host, 0)); s.listen(128)
    return s

def dial(srv, port):
    c = socket.socket(srv.family)
    try:
        c.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
        c.bind((srv.getsockname()[0], port))
        c.connect(srv.getsockname()[:2])
        a, _ = srv.accept()
    except OSError:
        c.close(); raise
    for s in (c, a):                       # close with RST, so that no TIME_WAIT stays behind
        s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
    held.append((c, a))

def fill(name, srv):
    before, err = len(held), ""
    for p in PORTS:
        try: dial(srv, p)
        except OSError as e: err = errno.errorcode[e.errno]; break
    print(f"{name:<34}{len(held) - before:>5} new {len(held):>5} open  {err or 'all 1000 ports used'}")

A, B, C = listener(), listener(), listener("::1")
hard = resource.getrlimit(resource.RLIMIT_NOFILE)[1]
resource.setrlimit(resource.RLIMIT_NOFILE, (256, hard))
fill("listener A, 256 descriptors", A)
for pair in held: [s.close() for s in pair]
held.clear()
resource.setrlimit(resource.RLIMIT_NOFILE, (8192, hard))
fill("listener A, 8192 descriptors", A)
try: dial(A, PORTS[0])
except OSError as e: print(f"{'listener A, port 20000 again':<34}{0:>5} new {len(held):>5} open  {errno.errorcode[e.errno]}")
fill("listener B, another port", B)
fill("listener C, another address ::1", C)
