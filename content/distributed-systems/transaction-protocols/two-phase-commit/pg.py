# A throwaway PostgreSQL in a temporary folder, reached only through its own socket. The measuring programs import it.
import atexit, ctypes, glob, os, shutil, signal, subprocess, sys, tempfile, time

BIN = os.path.dirname(shutil.which("initdb") or "/opt/homebrew/opt/postgresql@17/bin/initdb")
if not os.path.exists(BIN + "/initdb"):
    sys.exit("PostgreSQL isn't here: initdb was not found")
lib = subprocess.run([BIN + "/pg_config", "--libdir"], capture_output=True, text=True).stdout.strip()
pq = ctypes.CDLL((glob.glob(lib + "/libpq.dylib") + glob.glob(lib + "/libpq.so*"))[0])
for name, result in dict(PQconnectdb=ctypes.c_void_p, PQexec=ctypes.c_void_p, PQgetvalue=ctypes.c_char_p,
                         PQerrorMessage=ctypes.c_char_p, PQresultErrorMessage=ctypes.c_char_p).items():
    getattr(pq, name).restype = result

class Conn:
    def __init__(self, home, db="postgres"):
        self.c = ctypes.c_void_p(pq.PQconnectdb(f"host={home} dbname={db} user=postgres".encode()))
        if pq.PQstatus(self.c):
            raise RuntimeError(pq.PQerrorMessage(self.c).decode())

    def q(self, sql):                              # one call, its rows as lists of strings
        r = ctypes.c_void_p(pq.PQexec(self.c, sql.encode()))
        try:
            if pq.PQresultStatus(r) not in (1, 2):
                raise RuntimeError(pq.PQresultErrorMessage(r).decode().strip())
            return [[pq.PQgetvalue(r, i, j).decode() for j in range(pq.PQnfields(r))] for i in range(pq.PQntuples(r))]
        finally:
            pq.PQclear(r)

    def one(self, sql):
        return self.q(sql)[0][0]

    def cut(self):                                 # the line breaks, as when the program at this end dies
        pq.PQfinish(self.c)

def start(*settings):                              # returns the folder. Server and folder go away at the end
    home = tempfile.mkdtemp(prefix="pg-")
    def stop(*_):
        subprocess.run([BIN + "/pg_ctl", "-D", home + "/data", "-m", "immediate", "stop"], capture_output=True)
        shutil.rmtree(home, ignore_errors=True)
    atexit.register(stop)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    subprocess.run([BIN + "/initdb", "-D", home + "/data", "-U", "postgres", "-A", "trust", "-N", "--locale=C", "-E", "UTF8"],
                   check=True, capture_output=True)
    options = " ".join(f"-c {s}" for s in ("listen_addresses=''", f"unix_socket_directories={home}", "max_connections=200") + settings)
    OPTIONS[home] = options
    run(home)
    return home

OPTIONS = {}
def run(home):
    subprocess.run([BIN + "/pg_ctl", "-D", home + "/data", "-w", "-l", home + "/log", "-o", OPTIONS[home], "start"],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def crash_and_restart(home):                       # like a power cut for the processes: no goodbye, then up again
    subprocess.run([BIN + "/pg_ctl", "-D", home + "/data", "-m", "immediate", "stop"], check=True, capture_output=True)
    run(home)
