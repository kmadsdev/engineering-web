"""One session with a real server: load order 17 twice, change it, flush, commit. Then the same with somebody else in between.
Prints what the program did and what the server wrote into its log. Run it alone: python3 session.py"""
import os, re, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from pg import SHOP, Server
from step1 import Order
import step4

class Pg:                                        # gives build/step4.py a PostgreSQL instead of SQLite
    def __init__(self, connection):
        self.connection = connection
    def run(self, sql, *values):
        parts = sql.split("?")
        self.rows = self.connection.run("".join(part + (f"${i + 1}" if i < len(parts) - 1 else "") for i, part in enumerate(parts)), *values)
        self.rowcount = int((re.findall(r"\d+$", self.connection.tag) or [0])[0])
        say(sql.split(" SET")[0].split(" FROM")[0] + f" ... {self.connection.tag}")
        return self
    def __iter__(self):
        return iter(self.rows)

def say(text):
    print(f"{(time.perf_counter() - start) * 1000:7.2f} ms  {text}")

server = Server("log_statement=all", "log_duration=on", "log_line_prefix='%m [%p] '")
server.script("SET log_statement = 'none'; SET log_duration = off;" + SHOP)
connection, other = server.connect(0.0005), server.connect(0.0005)
for conn in (connection, other): conn.run("SELECT id FROM orders WHERE id = 1")
for disturbed in (False, True):
    print("--- somebody else cancels the order" if disturbed else "--- alone")
    other.run("UPDATE orders SET status = 'open', version = 3 WHERE id = 17")
    session, start = step4.Session(Pg(connection)), time.perf_counter()
    order = session.get(Order, 17)
    again = session.get(Order, 17)
    say(f"load 17 again: same object {order is again}, no statement")
    if disturbed:
        other.run("UPDATE orders SET status = 'cancelled', version = version + 1 WHERE id = 17")
        say("(the other server: UPDATE 1)")
    order.status = "packed"
    say(f"order.status = {order.status!r}: no statement, noted as {session.changes(order)}")
    try:
        session.commit()
    except step4.Stale as error:
        say(f"Stale: {error}")
print("--- the server's log of the first session")
with open(server.dir + "/log") as log:
    lines = [line.rstrip() for line in log]
lines = lines[next(i for i, line in enumerate(lines) if "address" in line and "execute" in line) - 2:]
at = next(i for i, line in enumerate(lines) if "COMMIT" in line)
print("\n".join(re.sub(r"^\S+ (\S+) \S+ \[\d+\] ", r"\1 ", line) for line in lines[:at + 2]))
