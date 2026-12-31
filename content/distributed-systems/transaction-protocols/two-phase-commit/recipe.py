# The commands of the page for finding and ending a forgotten promise, tried by three different roles.
# Run: python3 recipe.py          needs PostgreSQL 13 or later
import pg

home = pg.start("max_prepared_transactions=10")
off = pg.start()                                   # a server as it comes: max_prepared_transactions is 0
def attempt(who, db, sql, home=home):
    try:
        c = pg.pq.PQconnectdb(f"host={home} dbname={db} user={who}".encode())
        conn = pg.Conn.__new__(pg.Conn)
        conn.c = pg.ctypes.c_void_p(c)
        rows = conn.q(sql)
        print(f"{who}@{db}: {sql.split(' FROM')[0][:60]}\n    " + ("\n    ".join(" | ".join(r) for r in rows) or "done"))
    except RuntimeError as e:
        print(f"{who}@{db}: {sql[:60]}\n    " + "\n    ".join(str(e).splitlines()))

admin = pg.Conn(home)
admin.q("CREATE ROLE app LOGIN"); admin.q("CREATE ROLE watcher LOGIN"); admin.q("CREATE DATABASE shop OWNER app")
attempt("postgres", "postgres", "BEGIN; CREATE TABLE t (n int); PREPARE TRANSACTION 'test-march'", off)
pg.pq.PQcmdStatus.restype = pg.ctypes.c_char_p
app = pg.Conn(home, "shop")
def answer(sql):
    r = pg.ctypes.c_void_p(pg.pq.PQexec(app.c, sql.encode()))
    return pg.pq.PQcmdStatus(r).decode() or pg.pq.PQresultErrorMessage(r).decode().strip()
print("a statement failed, and the program prepares all the same:")
for sql in ("BEGIN", "SELECT 1 / 0", "PREPARE TRANSACTION 'T9'"):
    print(f"    {sql:42} {answer(sql)}")
print("    promises in pg_prepared_xacts:", app.one("SELECT count(*) FROM pg_prepared_xacts"))
app.q("SET ROLE app; CREATE TABLE test (n int); BEGIN; INSERT INTO test VALUES (1); PREPARE TRANSACTION 'test-march'")
app.cut()
attempt("watcher", "shop", "SELECT gid, database, owner, age(transaction), prepared < now() - interval '0 minutes' AS late FROM pg_prepared_xacts ORDER BY prepared")
attempt("watcher", "shop", "ROLLBACK PREPARED 'test-march'")
attempt("postgres", "postgres", "ROLLBACK PREPARED 'test-march'")
attempt("app", "shop", "ROLLBACK PREPARED 'test-march'")
attempt("watcher", "shop", "SELECT count(*) FROM pg_prepared_xacts")
