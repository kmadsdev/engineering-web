# Step 2: two machines in a row, and each reads a doubled field in its own way. Run: python3 step2.py
import socket, threading
from step1 import read_head, values

SHOPS = {"shop.example"}                       # the front lets only this host through
first, last = (lambda found: found[0]), (lambda found: found[-1])

def read_request(stream, rule):
    """One request from a connection -> (start line, fields, head, body), or None at its end."""
    head = b""
    while not head.endswith(b"\r\n\r\n"):
        line = stream.readline()
        if not line:
            return None
        head += line
    start, fields = read_head(head)
    lengths = values(fields, "content-length")
    return start, fields, head, stream.read(int(rule(lengths))) if lengths else b""

def service(connection, rule):
    """The second machine. It answers each request with what it has understood."""
    with connection, connection.makefile("rb") as stream:
        while request := read_request(stream, rule):
            start, fields, head, body = request
            connection.sendall(f"{start.split()[1]} on {rule(values(fields, 'host'))}\n".encode())

class Front:
    """The first machine. It checks the host, then passes the bytes on as they came, all over one connection."""
    def __init__(self, front_rule, service_rule):
        self.rule = front_rule
        self.line, other = socket.socketpair()
        self.answers = self.line.makefile("rb")
        threading.Thread(target=service, args=(other, service_rule), daemon=True).start()

    def handle(self, raw):
        ours, theirs = socket.socketpair()     # the caller's own connection
        with ours, theirs, theirs.makefile("rb") as stream:
            ours.sendall(raw)
            start, fields, head, body = read_request(stream, self.rule)
        if self.rule(values(fields, "host")) not in SHOPS:
            return "403 from the front"
        self.line.sendall(head + body)
        return "200 " + self.answers.readline().decode().strip()

TWO_HOSTS = b"GET /orders HTTP/1.1\r\nHost: shop.example\r\nHost: admin.example\r\n\r\n"
HIDDEN = b"GET /orders?all=1 HTTP/1.1\r\nX-Rest: "
TWO_LENGTHS = (b"POST /note HTTP/1.1\r\nHost: shop.example\r\nContent-Length: %d\r\nContent-Length: 5\r\n\r\nhello" % (5 + len(HIDDEN))) + HIDDEN
LIVIA = b"GET /orders/4 HTTP/1.1\r\nHost: shop.example\r\n\r\n"

if __name__ == "__main__":
    for name, rules in (("both read the first", (first, first)), ("first, then last", (first, last))):
        front = Front(*rules)
        print(name)
        print("  Bruno, two hosts   :", front.handle(TWO_HOSTS))
        print("  Bruno, two lengths :", front.handle(TWO_LENGTHS))
        print("  Livia, /orders/4   :", front.handle(LIVIA))
