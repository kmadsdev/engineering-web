# Two PostgreSQL servers of your own, leader L and follower F1, in a folder that disappears afterwards.
# Used by capture.py, positions.py and trouble.py. Needs the programs of PostgreSQL 17 (PGBIN, or in the PATH).
import atexit, os, shutil, signal, socket, struct, subprocess, sys, tempfile, time

BIN = os.environ.get("PGBIN") or next((p for p in ("/opt/homebrew/opt/postgresql@17/bin", "/usr/lib/postgresql/17/bin")
                                       if os.path.exists(p + "/initdb")), os.path.dirname(shutil.which("initdb") or ""))
ROOT = tempfile.mkdtemp(prefix="pair")
BEGUN = set()                                               # servers that were started at least once
SETTINGS = {"listen_addresses": "", "autovacuum": "off", "checkpoint_timeout": "1h", "shared_buffers": "256MB",
            "max_wal_size": "4GB", "logging_collector": "off", "log_min_messages": "warning"}

def tool(name, *args, check=True):
    env = dict(os.environ, LC_ALL="C", TZ="UTC")
    r = subprocess.run([os.path.join(BIN, name), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, timeout=50)
    if check and r.returncode:
        sys.exit(f"{name} failed:\n{r.stdout.decode()}")
    return r.stdout.decode()

class Conn:
    """A connection in PostgreSQL's own protocol: each message is one letter, a length and the content."""
    def __init__(self, folder, **options):
        self.s = socket.socket(socket.AF_UNIX); self.s.connect(folder + "/.s.PGSQL.5432"); self.s.settimeout(50)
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
        BEGUN.add(self.name)
        text = tool("pg_ctl", "-D", self.dir, "-w", "-l", self.dir + ".log", "-o", f"-k {self.door}", "start", check=False)
        if "server started" not in text: sys.exit(text + open(self.dir + ".log").read()[-1500:])
    def stop(self, how="fast"): tool("pg_ctl", "-D", self.dir, "-m", how, "-w", "stop", check=False)
    def connect(self, **options): return Conn(self.door, **options)

def leader(first_segment=None, **settings):
    L = Server("L"); tool("initdb", "-D", L.dir, "-U", "ada", "-A", "trust", "-N", "--no-locale", "-E", "UTF8")
    if first_segment: tool("pg_resetwal", "-l", first_segment, "-D", L.dir)
    L.set(**{**SETTINGS, **settings}); L.start()
    return L

def follower(L, name="F1", through=None):
    F = Server(name)
    tool("pg_basebackup", "-h", L.door, "-U", "ada", "-D", F.dir, "-R", "-C", "-S", name.lower(), "-c", "fast")
    F.set(primary_conninfo=f"host={through or L.door} user=ada application_name={name}"); F.start()
    return F

def wait(what, seconds=40):
    end = time.monotonic() + seconds
    while not what():
        if time.monotonic() > end: sys.exit("waited too long")
        time.sleep(0.002)

def tidy(*_):
    signal.signal(signal.SIGTERM, signal.SIG_IGN); signal.signal(signal.SIGINT, signal.SIG_IGN)
    for name in sorted(BEGUN):                              # a server that is just starting has no pid file yet: look twice
        for _ in range(2):
            if os.path.exists(f"{ROOT}/{name}/postmaster.pid"): Server(name).stop("immediate")
            time.sleep(0.2)
    shutil.rmtree(ROOT, ignore_errors=True)
atexit.register(tidy)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
