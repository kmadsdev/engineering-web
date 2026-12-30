"""The bytes of one lazy load, as they cross the wire to PostgreSQL 17 and back. Run: python3 wire.py"""
from pg import SHOP, Server
server = Server()
server.script(SHOP)
db = server.connect()
db.trips = db.sent = db.received = 0
row = db.run("SELECT id, name, country FROM customers WHERE id = $1", 17)
names = {"P": "Parse", "B": "Bind", "D": "Describe", "E": "Execute", "S": "Sync"}
back = {"1": "ParseComplete", "2": "BindComplete", "T": "RowDescription", "D": "DataRow", "C": "CommandComplete", "Z": "ReadyForQuery"}
def show(packets, words):
    for packet in packets:
        text = "".join(chr(b) if 32 <= b < 127 else "." for b in packet)
        print(f"{words[chr(packet[0])]:16} {len(packet):3} B  {packet[:14].hex(' ') + (' ...' if len(packet) > 14 else ''):46} {text[:66]}")
print("to the server")
show(db.request, names)
print("back")
show(db.raw, back)
print(db.sent, "bytes there,", db.received, "bytes back, for", row)
assert db.sent == sum(map(len, db.request)) and row == [(17, "Customer 17", "PT")]
