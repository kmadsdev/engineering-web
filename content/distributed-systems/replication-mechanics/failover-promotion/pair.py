# Two PostgreSQL servers of your own, in a folder that disappears afterwards, and a line between them that can be
# slow or cut. Used by histories.py and takeover.py. Needs the programs of PostgreSQL 17 (PGBIN, or in the PATH).
import atexit, os, queue, shutil, signal, socket, struct, subprocess, sys, tempfile, threading, time

BIN = os.environ.get("PGBIN") or next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin")
                                       if os.path.exists(p + "/initdb")), os.path.dirname(shutil.which("initdb") or ""))
ROOT = tempfile.mkdtemp(prefix="pair")
SETTINGS = {"listen_addresses": "", "autovacuum": "off", "checkpoint_timeout": "1h", "shared_buffers": "64MB",
            "max_wal_size": "4GB", "wal_keep_size": "1GB", "wal_log_hints": "on", "wal_sync_method": "open_datasync", "logging_collector": "off", "log_min_messages": "warning"}

def tool(name, *args, check=True):
    env = dict(os.environ, LC_ALL="C", TZ="UTC")
    r = subprocess.run([os.path.join(BIN, name), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=50)
    if check and r.returncode:
        sys.exit(f"{name} failed:\n{r.stdout.decode()}")
    return r.stdout.decode()

class Conn:
    """A connection in PostgreSQL's own protocol: each message is one letter, a length and the content."""
    def __init__(self, folder, seconds=50, **options):
        self.s = socket.socket(socket.AF_UNIX); self.s.settimeout(seconds); self.s.connect(folder + "/.s.PGSQL.5432")
        words = dict(user="ada", database="postgres", **options)
        body = struct.pack(">i", 196608) + b"".join(k.encode() + b"\0" + v.encode() + b"\0" for k, v in words.items()) + b"\0"
        self.s.sendall(struct.pack(">i", len(body) + 4) + body)
        self.answer()
    def exactly(self, n):
        data = b""
        while len(data) < n:
            more = self.s.recv(n - len(data))
            if not more: raise ConnectionError("server closed the connection")
            data += more
        return data
    def answer(self):
        rows, error = [], None
        while True:
            kind, size = struct.unpack(">ci", self.exactly(5)); body = self.exactly(size - 4)
            if kind == b"D":
                row, at = [], 2
                for _ in range(struct.unpack(">h", body[:2])[0]):
                    n, = struct.unpack(">i", body[at:at + 4]); at += 4
                    row.append(None if n < 0 else body[at:at + n].decode()); at += max(n, 0)
                rows.append(row)
            elif kind == b"E": error = {p[:1].decode(): p[1:].decode() for p in body.split(b"\0") if p}
            elif kind == b"Z": break
        if error: raise RuntimeError("ERROR:  " + error["M"] + ("\nDETAIL:  " + error["D"] if "D" in error else ""))
        return rows
    def ask(self, sql):
        self.start(sql); return self.answer()
    def start(self, sql):
        body = sql.encode() + b"\0"; self.s.sendall(b"Q" + struct.pack(">i", len(body) + 4) + body)
    def one(self, sql): return self.ask(sql)[0][0]

class Server:
    def __init__(self, name):
        self.name, self.dir, self.door = name, f"{ROOT}/{name}", f"{ROOT}/{name}.s"     # data, and the folder of its socket
        os.makedirs(self.door, exist_ok=True)
    def set(self, **values):
        with open(self.dir + "/postgresql.auto.conf", "a") as f:
            f.writelines(f"{k} = '{v}'\n" for k, v in values.items())
    def start(self):
        text = tool("pg_ctl", "-D", self.dir, "-w", "-l", self.dir + ".log", "-o", f"-k {self.door}", "start", check=False)
        if "server started" not in text: sys.exit(text + open(self.dir + ".log").read()[-1500:])
    def stop(self, how="fast"): tool("pg_ctl", "-D", self.dir, "-m", how, "-w", "stop", check=False)
    def connect(self, **options): return Conn(self.door, **options)

class Line:
    """The cable to a server: a socket of its own that passes everything on, late if `late` is set, and nothing after a cut."""
    def __init__(self, server):
        self.server, self.dir, self.late, self.whole, self.ends = server, tempfile.mkdtemp(dir=ROOT), 0.0, True, []
        self.door = socket.socket(socket.AF_UNIX); self.door.bind(self.dir + "/.s.PGSQL.5432"); self.door.listen()
        threading.Thread(target=self.serve, daemon=True).start()
    def serve(self):
        while True:
            near, _ = self.door.accept(); far = socket.socket(socket.AF_UNIX)
            try:
                if not self.whole: raise OSError
                far.connect(self.server.door + "/.s.PGSQL.5432")
            except OSError: near.close(); continue
            self.ends += [near, far]
            for a, b, slow in ((near, far, False), (far, near, True)):
                q = queue.Queue()
                threading.Thread(target=self.read, args=(a, q, slow), daemon=True).start()
                threading.Thread(target=self.pass_on, args=(b, q), daemon=True).start()
    def read(self, a, q, slow):
        while True:
            try: data = a.recv(1 << 16)
            except OSError: data = b""
            q.put((time.monotonic() + self.late * slow, data))
            if not data: return
    def pass_on(self, b, q):
        while True:
            due, data = q.get()
            while (left := due - time.monotonic()) > 0: time.sleep(left / 2 if left > 0.0005 else 0)
            if not self.whole: return                       # what was still on its way is gone
            try: b.sendall(data) if data else b.shutdown(socket.SHUT_WR)
            except OSError: return
    def cut(self):
        self.whole = False
        for s in self.ends:
            try: s.shutdown(socket.SHUT_RDWR)
            except OSError: pass
        self.ends = []

def leader(first_segment=None, **settings):
    L = Server("L"); tool("initdb", "-D", L.dir, "-U", "ada", "-A", "trust", "-N", "--no-locale", "-E", "UTF8")
    if first_segment: tool("pg_resetwal", "-l", first_segment, "-D", L.dir)
    L.set(**{**SETTINGS, **settings}); L.start()
    return L

def follower(L, line):
    F = Server("F1")
    tool("pg_basebackup", "-h", L.door, "-U", "ada", "-D", F.dir, "-R", "-c", "fast", "-N")
    F.set(primary_conninfo=f"host={line.dir} user=ada application_name=f1"); F.start()
    return F

def wait(what, seconds=40):
    end = time.monotonic() + seconds
    while not what():
        if time.monotonic() > end: sys.exit("waited too long")
        time.sleep(0.002)

def tidy(*_):
    for name in ("F1", "L"):
        if os.path.exists(f"{ROOT}/{name}/postmaster.pid"): Server(name).stop("immediate")
    shutil.rmtree(ROOT, ignore_errors=True)
atexit.register(tidy)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
