"""A throwaway PostgreSQL 17 and the smallest client that speaks its language, for the measuring programs of this page.
A round trip through the socket of one computer takes some 0.05 ms. `delay` adds what a network would add."""
import atexit, os, shutil, signal, socket, struct, subprocess, sys, tempfile, time
BIN = os.environ.get("PGBIN", "/opt/homebrew/opt/postgresql@17/bin")

class Server:
    def __init__(self, *settings):
        self.dir = tempfile.mkdtemp(prefix="orm-")
        atexit.register(self.stop)
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))       # runs atexit too
        subprocess.run([BIN + "/initdb", "-D", self.dir, "-U", "thea", "-A", "trust", "--locale=C", "-E", "UTF8", "-N"],
                       check=True, stdout=subprocess.DEVNULL)
        options = ["listen_addresses=''", f"unix_socket_directories='{self.dir}'", *settings]
        subprocess.run([BIN + "/pg_ctl", "-D", self.dir, "-w", "-l", self.dir + "/log", "-o", " ".join("-c " + o for o in options), "start"],
                       check=True, stdout=subprocess.DEVNULL)
    def stop(self):
        subprocess.run([BIN + "/pg_ctl", "-D", self.dir, "-m", "immediate", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.rmtree(self.dir, ignore_errors=True)
    def script(self, text):
        subprocess.run([BIN + "/psql", "-h", self.dir, "-U", "thea", "-X", "-q", "-v", "ON_ERROR_STOP=1", "postgres"], input=text, text=True, check=True)
    def connect(self, delay=0):
        return Connection(self.dir + "/.s.PGSQL.5432", delay)

def message(kind, body):                         # one letter, the length, the content
    return kind + struct.pack("!i", len(body) + 4) + body

class Connection:
    def __init__(self, path, delay):
        self.sock, self.delay = socket.socket(socket.AF_UNIX), delay
        self.sock.connect(path)
        self.file = self.sock.makefile("rb", buffering=1 << 16)
        self.trips = self.sent = self.received = 0
        self.sock.sendall(message(b"", struct.pack("!i", 196608) + b"user\0thea\0database\0postgres\0\0"))
        self.answer()
    def answer(self):
        rows, types, error, self.raw = [], [], None, []
        while True:
            head = self.file.read(5)
            body = self.file.read(struct.unpack("!i", head[1:])[0] - 4)
            self.received += 5 + len(body)
            kind = head[:1]
            if len(self.raw) < 12: self.raw.append(head + body)
            if kind == b"T":                     # the columns: names and types
                at = 2
                for _ in range(struct.unpack("!h", body[:2])[0]):
                    at = body.index(b"\0", at) + 1
                    types.append(struct.unpack("!i", body[at + 6:at + 10])[0])
                    at += 18
            elif kind == b"D":                   # one row: for each column its length and its text
                at, row = 2, []
                for oid in types:
                    size = struct.unpack_from("!i", body, at)[0]
                    at += 4
                    value = None if size < 0 else body[at:at + size].decode()
                    at += max(size, 0)
                    row.append(int(value) if value is not None and oid in (20, 21, 23) else value)
                rows.append(tuple(row))
            elif kind == b"C": self.tag = body[:-1].decode()
            elif kind == b"E": error = body.replace(b"\0", b" | ").decode()
            elif kind == b"Z":
                if error: raise RuntimeError(error)
                return rows
    def run(self, sql, *values):
        """One statement with its values apart from the text, one round trip."""
        text = [str(value).encode() for value in values]
        bind = b"\0\0" + struct.pack("!hh", 0, len(text)) + b"".join(struct.pack("!i", len(t)) + t for t in text) + struct.pack("!h", 0)
        self.request = [message(b"P", b"\0" + sql.encode() + b"\0" + struct.pack("!h", 0)), message(b"B", bind),
                        message(b"D", b"P\0"), message(b"E", b"\0" + struct.pack("!i", 0)), message(b"S", b"")]
        packet = b"".join(self.request)
        self.trips += 1
        self.sent += len(packet)
        self.sock.sendall(packet)
        try:
            return self.answer()
        finally:
            end = time.perf_counter() + self.delay
            while time.perf_counter() < end: pass      # sleep() is too coarse for 0.1 ms

SHOP = """
CREATE TABLE customers (id bigint PRIMARY KEY, name text NOT NULL, country char(2) NOT NULL);
CREATE TABLE orders (id bigint PRIMARY KEY, customer_id bigint NOT NULL REFERENCES customers, address text NOT NULL,
  status text NOT NULL, total_cents int NOT NULL, version int NOT NULL);
CREATE TABLE items (id bigint PRIMARY KEY, order_id bigint NOT NULL REFERENCES orders, sku text NOT NULL, quantity int NOT NULL);
CREATE TABLE events (id bigint PRIMARY KEY, order_id bigint NOT NULL REFERENCES orders, what text NOT NULL);
INSERT INTO customers SELECT i, 'Customer ' || i, (ARRAY['DE','PT','BR','FR','IT'])[1 + i / 10 % 5] FROM generate_series(1, 200000) i;
INSERT INTO orders SELECT i, 1 + (i::bigint * 7919 - 1) % 20000 * 10, 'Mill Lane ' || i % 200, CASE WHEN i <= 100 THEN 'open' ELSE 'packed' END,
  500 + (i::bigint * 104729 % 20000)::int, 3 FROM generate_series(1, 100000) i;
INSERT INTO items SELECT i, 1 + (i - 1) / 3, 'SKU-' || lpad((i::bigint * 31 % 2000)::text, 6, '0'), 1 + i % 2 FROM generate_series(1, 300000) i;
INSERT INTO events SELECT i, 1 + (i - 1) / 4, (ARRAY['created','paid','checked','queued'])[1 + (i - 1) % 4] FROM generate_series(1, 400000) i;
CREATE INDEX ON orders (id) WHERE status = 'open';
CREATE INDEX ON items (order_id);
CREATE INDEX ON events (order_id);
VACUUM ANALYZE;"""
