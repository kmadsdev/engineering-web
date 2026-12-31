# A leader and one follower, both real PostgreSQL servers in a temporary folder, for levels.py and waiting.py.
# Between them stands a proxy that holds every byte back, as a cable of some length would.
import atexit, multiprocessing, os, queue, shutil, signal, socket, subprocess, sys, tempfile, threading, time

BIN = next((d for d in (os.environ.get("PGBIN", ""), "/opt/homebrew/opt/postgresql@17/bin", os.path.dirname(shutil.which("initdb") or ""))
            if d and os.path.exists(os.path.join(d, "initdb"))), None)

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]

def pump(src, dst, one_way):                       # read at once, pass on when the time has come
    waiting = queue.Queue()
    def write():
        while True:
            due, data = waiting.get()
            while (left := due - time.perf_counter()) > 0:
                if left > 0.0006: time.sleep(left / 2)      # a long sleep oversleeps, so sleep in halves and wait busily at the end
            try: dst.sendall(data) if data else dst.shutdown(socket.SHUT_WR)
            except OSError: return
            if not data: return
    threading.Thread(target=write, daemon=True).start()
    while True:
        try: data = src.recv(1 << 16)
        except OSError: data = b""
        waiting.put((time.perf_counter() + one_way.value, data))
        if not data: return

def proxy(port, target, one_way, parent):
    threading.Thread(target=lambda: (parent.recv() if parent.poll(None) else 0, os._exit(0)), daemon=True).start()
    door = socket.create_server(("127.0.0.1", port))
    while True:
        a, _ = door.accept()
        b = socket.create_connection(("127.0.0.1", target))
        for s in (a, b): s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        for x, y in ((a, b), (b, a)): threading.Thread(target=pump, args=(x, y, one_way), daemon=True).start()

class Cluster:
    def __init__(self, settings="", follower=""):
        if not BIN: sys.exit("PostgreSQL not found. Set PGBIN to the folder that holds initdb.")
        self.dir = tempfile.mkdtemp(prefix="ad48-")
        atexit.register(self.close)
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
        self.port, self.fport, self.pport = free_port(), free_port(), free_port()
        self.L, self.F = os.path.join(self.dir, "L"), os.path.join(self.dir, "F1")
        self.run("initdb", "-D", self.L, "-U", "shop", "-A", "trust", "--no-sync", "-E", "UTF8", "--locale=C")
        with open(self.L + "/postgresql.conf", "a") as f:
            f.write(f"listen_addresses='127.0.0.1'\nport={self.port}\nunix_socket_directories='{self.dir}'\nautovacuum=off\n"
                    f"checkpoint_timeout=1h\nlc_messages='C'\n{settings}\n")
        self.start(self.L)
        self.one_way = multiprocessing.Value("d", 0.0, lock=False)
        theirs, self.line = multiprocessing.Pipe(False)
        self.px = multiprocessing.Process(target=proxy, args=(self.pport, self.port, self.one_way, theirs), daemon=True)
        self.px.start()
        self.run("pg_basebackup", "-h", self.dir, "-p", str(self.port), "-U", "shop", "-D", self.F, "-c", "fast", "--no-sync")
        with open(self.F + "/postgresql.conf", "a") as f:
            f.write(f"port={self.fport}\nprimary_conninfo='host=127.0.0.1 port={self.pport} user=shop application_name=f1'\n{follower}\n")
        open(self.F + "/standby.signal", "w").close()
        self.start(self.F)
        self.until("select count(*) from pg_stat_replication where state='streaming'", "1")

    def run(self, tool, *args):
        r = subprocess.run([os.path.join(BIN, tool), *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if r.returncode: sys.exit(f"{tool}: {r.stdout}")
        return r.stdout
    def start(self, d):
        with open(d + ".log", "a") as log:            # the server must not keep our own output open
            subprocess.run([BIN + "/pg_ctl", "-D", d, "-w", "-l", d + ".log", "start"], stdout=log, stderr=log, check=True)
    def stop(self, d, mode="immediate"):
        subprocess.run([BIN + "/pg_ctl", "-D", d, "-m", mode, "-w", "stop"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    def psql(self, *sql, flags=(), wait=True):
        cmd = [BIN + "/psql", "-X", "-h", self.dir, "-p", str(self.port), "-U", "shop", "postgres", *flags]
        for s in sql: cmd += ["-c", s]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        return p.communicate()[0].strip() if wait else p
    def one(self, sql): return self.psql(sql, flags=("-A", "-t"))
    def until(self, sql, answer, limit=20):
        end = time.time() + limit
        while self.one(sql) != answer:
            if time.time() > end: sys.exit(f"gave up waiting for: {sql} = {answer}")
            time.sleep(0.02)
    def set(self, **kw):
        for k, v in kw.items(): self.one(f"alter system set {k} = '{v}'")
        self.one("select pg_reload_conf()")
    def close(self):
        for d in (self.F, self.L):
            if os.path.exists(d + "/postmaster.pid"): self.stop(d)
        if getattr(self, "line", None): self.line.close()
        if getattr(self, "px", None): self.px.terminate()
        shutil.rmtree(self.dir, ignore_errors=True)
