# Step 5: a note for the whole floor. The text lies there once, each mailbox gets a pointer. Run: python3 step5.py
import asyncio, os, tempfile
import step4
from step1 import until

class Server(step4.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists seen(sender text, id text, seq int, primary key(sender, id));
        create table if not exists conversation(name text primary key, last_seq int);
        create table if not exists member(conv text, device text, primary key(conv, device));
        create table if not exists post(conv text, seq int, sender text, clock text, text text, primary key(conv, seq));
        create table if not exists mailbox(device text, pos int, conv text, seq int, primary key(device, pos));"""
    def conv(self, me, frame): return frame["to"]                      # Ana writes to the group, not to people
    def receivers(self, me, frame):
        return [d for d, in self.db.execute("select device from member where conv = ? and device != ?", (frame["to"], me))]
    def keep(self, me, frame, conv, seq):
        self.db.execute("insert into post values(?,?,?,?,?)", (conv, seq, me, frame["clock"], frame["text"]))
        for d in self.receivers(me, frame):
            self.db.execute("insert into mailbox values(?,?,?,?)", (d, self.next_pos(d), conv, seq))
    def waiting(self, device, after):
        for row in self.db.execute("select pos, m.conv, m.seq, sender, clock, text from mailbox m join post p"
                                   " on m.conv = p.conv and m.seq = p.seq where device = ? and pos > ? order by pos",
                                   (device, after)):
            yield dict(zip(("pos", "conv", "seq", "sender", "clock", "text"), row))

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    count = lambda table: server.db.execute(f"select count(*) from {table}").fetchone()[0]
    names = ["ana", "rui"] + [f"flat{i}" for i in range(1, 19)]
    with server.db: server.db.executemany("insert into member values('floor', ?)", [(n,) for n in names])
    phones = {n: step4.Phone(n, port) for n in names}
    def report(): print("texts stored:", count("post"), "| pointers that wait:", count("mailbox"),
                        "| screens that show it:", sum(len(p.screen) for p in phones.values()))
    for n in names[:12]: await phones[n].connect()                     # 12 of the 20 are connected
    await until(lambda: len(server.online) == 12)
    phones["ana"].send("floor", "Party on Saturday", clock="18:00")
    await until(lambda: phones["ana"].ticks and count("mailbox") == 8); report()
    for n in names[12:]: await phones[n].connect()
    await until(lambda: count("mailbox") == 0); report()

if __name__ == "__main__": asyncio.run(main())
