# Records what L and F1 say to each other while T1's debit travels, with a listener in the middle.
# python3 capture.py writes t1.json (needs PostgreSQL 17). decode.py explains it, also on a computer without PostgreSQL.
import json, os, re, select, socket, threading, time
from pair import ROOT, Conn, follower, leader, tool, wait

TARGET, heard = 0x5A3F8210, []                              # where the debit of T1 has to lie

def listen(folder, to):
    os.mkdir(folder); door = socket.socket(socket.AF_UNIX); door.bind(folder + "/.s.PGSQL.5432"); door.listen()
    def serve():
        while True:
            f1, _ = door.accept(); l = socket.socket(socket.AF_UNIX); l.connect(to + "/.s.PGSQL.5432")
            threading.Thread(target=pump, args=(f1, l), daemon=True).start()
    def pump(f1, l):
        rest, first = {f1: b"", l: b""}, True
        while True:
            for s in select.select([f1, l], [], [])[0]:
                data = s.recv(1 << 20)
                if not data: return
                now = time.time(); (l if s is f1 else f1).sendall(data); rest[s] += data
                while len(rest[s]) >= 5:                    # cut the stream into messages
                    lead = 0 if s is f1 and first else 1    # the very first message has no letter
                    size = lead + int.from_bytes(rest[s][lead:lead + 4], "big")
                    if len(rest[s]) < size: break
                    heard.append(("F1" if s is f1 else "L", now, rest[s][:size])); rest[s] = rest[s][size:]
                    if s is f1: first = False
    threading.Thread(target=serve, daemon=True).start()

number = lambda lsn: int(lsn.split("/")[0], 16) << 32 | int(lsn.split("/")[1], 16)
def payload(position):                                      # bytes of records before a position: pages have headers
    pages, inside = divmod(position % (1 << 24), 8192)
    return pages * (8192 - 24) - (16 if pages else 0) + max(inside - (24 if pages else 40), 0)

L = leader("000000010000000000000058")         # the copy below moves on by two files, to 5A
listen(ROOT + "/line", L.door)
db = L.connect()
db.ask("CREATE TABLE accounts (id int PRIMARY KEY, owner text, balance bigint)")
db.ask("INSERT INTO accounts VALUES (7, 'Ana', 60000), (8, 'Bruno', 20000)")
F1 = follower(L, through=ROOT + "/line")
caught_up = lambda: db.ask("SELECT 1 FROM pg_stat_replication WHERE replay_lsn = pg_current_wal_insert_lsn()")
wait(caught_up)
hello = [(who, data.hex()) for who, _, data in heard[:40]]
db.ask("UPDATE accounts SET balance = 50000 WHERE id = 7")  # so the page is in the log since the last checkpoint
here = number(db.one("SELECT pg_current_wal_insert_lsn()"))
frame = 24 + 5 + 24 + 2                                     # headers of a message record: record, data, message, name
db.ask(f"SELECT pg_logical_emit_message(false, 'x', repeat('.', {payload(TARGET) - payload(here) - frame}), true)")
place = number(db.one("SELECT pg_current_wal_insert_lsn()"))
assert place == TARGET, f"the debit would lie at 0/{place:X}, run it again"
wait(caught_up); time.sleep(0.3); heard.clear()
db.ask("UPDATE accounts SET balance = balance - 10000 WHERE id = 7")
done = time.time()
wait(caught_up); time.sleep(0.2)
dump = tool("pg_waldump", "-p", L.dir + "/pg_wal", "-s", "0/5A3F8210", "-n", "2")
label = "".join(l for l in open(F1.dir + "/backup_label.old"))
json.dump({"hello": hello, "t1": [(w, round((t - heard[0][1]) * 1e6), d.hex()) for w, t, d in heard],
           "waldump": dump, "label": label, "ana": F1.connect().ask("SELECT * FROM accounts WHERE id = 7")}, open("t1.json", "w"), indent=1)
print(len(heard), "messages for T1, written to t1.json")
print(dump); print(label)
