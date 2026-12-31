# Does a bookmark (xid, id) survive a move to another server? Run: python3 move.py
# Two events are sent, two more wait. Then the database moves, once by dump and once by pg_upgrade, and a new event comes.
import subprocess
import pg

def server(home, what):
    options = f"-c listen_addresses='' -c unix_socket_directories={home} -c autovacuum=off"
    subprocess.run([pg.BIN + "/pg_ctl", "-D", home + "/data", "-w", "-l", home + "/log", "-o", options, what],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def look(home):                                    # the new event 7005, then what the bookmark's reader gets
    db = pg.Conn(home)
    db.q("INSERT INTO outbox VALUES (7005)")
    rows = db.q("""SELECT o.id FROM outbox o, bookmark b WHERE (o.xid, o.id) > (b.xid, b.id)
                   AND o.xid < pg_snapshot_xmin(pg_current_snapshot()) ORDER BY o.xid, o.id""")
    behind = db.q("SELECT o.id FROM outbox o, bookmark b WHERE (o.xid, o.id) <= (b.xid, b.id) AND o.id > 7002")
    db.cut()
    return f"the reader gets {[int(i) for i, in rows]}, behind the bookmark {[int(i) for i, in behind]}"

old, dumped, upgraded = (pg.start("autovacuum=off") for _ in range(3))
db = pg.Conn(old)
db.q("CREATE TABLE outbox (id bigint PRIMARY KEY, xid xid8 NOT NULL DEFAULT pg_current_xact_id()); CREATE TABLE bookmark (xid xid8, id bigint)")
for _ in range(1000):                              # the old server has done some work already
    db.q("SELECT pg_current_xact_id()")
for number in (7001, 7002, 7003, 7004):
    db.q(f"INSERT INTO outbox VALUES ({number})")
db.q("INSERT INTO bookmark SELECT xid, id FROM outbox WHERE id = 7002")
db.cut()

sql = subprocess.run([pg.BIN + "/pg_dump", "-h", old, "-U", "postgres", "postgres"], check=True, capture_output=True, text=True).stdout
subprocess.run([pg.BIN + "/psql", "-q", "-v", "ON_ERROR_STOP=1", "-h", dumped, "-U", "postgres", "postgres"], input=sql, check=True, capture_output=True, text=True)
print("dump and restore:", look(dumped))

for home in (old, upgraded):
    server(home, "stop")
subprocess.run([pg.BIN + "/pg_upgrade", "-b", pg.BIN, "-B", pg.BIN, "-d", old + "/data", "-D", upgraded + "/data", "-U", "postgres", "-s", upgraded],
               cwd=upgraded, check=True, capture_output=True)
server(upgraded, "start")
print("pg_upgrade:      ", look(upgraded))
