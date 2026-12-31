# What a log reader really gets: an outbox row and a message without a table, byte by byte. Run: python3 wire.py
import json, struct
import pg

home = pg.start("wal_level=logical")
db = pg.Conn(home)
db.q("""CREATE TABLE orders (id bigint PRIMARY KEY, total_cents bigint);
        CREATE TABLE outbox (id uuid PRIMARY KEY, aggregatetype text NOT NULL, aggregateid text NOT NULL, type text NOT NULL, payload jsonb);
        CREATE PUBLICATION events FOR TABLE outbox""")
db.q("SELECT pg_create_logical_replication_slot('relay', 'pgoutput')")
BODY = json.dumps({"order": 7001, "total_cents": 5990})
db.q(f"""BEGIN; INSERT INTO orders VALUES (7001, 5990);
         INSERT INTO outbox VALUES ('01a2c6b5-7001-7000-8000-000000007001', 'order', '7001', 'order.created', '{BODY}');
         DELETE FROM outbox; COMMIT""")                                    # written and removed at once: the table stays empty
db.q(f"BEGIN; INSERT INTO orders VALUES (7002, 1990); SELECT pg_logical_emit_message(true, 'outbox', '{BODY.replace('7001', '7002').replace('5990', '1990')}'); COMMIT")
rows = db.q("SELECT encode(data, 'hex') FROM pg_logical_slot_get_binary_changes('relay', NULL, NULL, 'proto_version', '1', 'publication_names', 'events', 'messages', 'true')")

def dump(data):
    for at in range(0, len(data), 16):
        part = data[at:at + 16]
        print(f"   {at:04x}  {part.hex(' '):47}  {''.join(chr(x) if 32 <= x < 127 else '.' for x in part)}")

names = {"B": "Begin", "C": "Commit", "R": "Relation", "I": "Insert", "D": "Delete", "M": "Message"}
for h, in rows:
    data = bytes.fromhex(h); kind = chr(data[0])
    print(f"{kind}  {names[kind]:9} {len(data):4} bytes", end="")
    if kind == "I":
        table, new, columns = struct.unpack(">IcH", data[1:8])
        print(f"   {columns} columns"); dump(data)
        at, values = 8, []
        for _ in range(columns):
            size = struct.unpack(">I", data[at + 1:at + 5])[0]
            values.append(data[at + 5:at + 5 + size].decode()); at += 5 + size
        assert at == len(data) and json.loads(values[4]) == json.loads(BODY)
        print("   read back:", values)
    elif kind == "M":
        flags, lsn = struct.unpack(">BQ", data[1:10]); end = data.index(0, 10)
        size = struct.unpack(">I", data[end + 1:end + 5])[0]
        assert end + 5 + size == len(data)
        print(f"   flags {flags} (part of a transaction), prefix {data[10:end].decode()!r}, {size} bytes: {data[end + 5:].decode()}")
    else:
        print()
print("\nrows in the table outbox:", db.one("SELECT count(*) FROM outbox"))
