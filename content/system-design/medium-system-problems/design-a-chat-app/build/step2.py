# Step 2: pigeonholes. First on the disk, then the tick, then the bell. Run: python3 step2.py
import asyncio, os, sqlite3, tempfile
import step1
from step1 import put, until

class Server(step1.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists mailbox(device text, pos int, sender text, text text, primary key(device, pos));"""
    def __init__(self, path):
        super().__init__(); self.rung = {}                  # line -> last position that went down this line
        self.db = sqlite3.connect(path); self.db.executescript(self.TABLES)
    def next_pos(self, device):                             # never max(pos) + 1: the mailbox is often empty
        self.db.execute("insert or ignore into box values(?, 0)", (device,))
        self.db.execute("update box set last_pos = last_pos + 1 where device = ?", (device,))
        return self.db.execute("select last_pos from box where device = ?", (device,)).fetchone()[0]
    def store(self, me, frame):                             # returns what the tick says, and who gets a ring
        self.db.execute("insert into mailbox values(?,?,?,?)",
                        (frame["to"], self.next_pos(frame["to"]), me, frame["text"]))
        return {}, [frame["to"]]
    def waiting(self, device, after):
        for pos, sender, text in self.db.execute("select pos, sender, text from mailbox where device = ?"
                                                 " and pos > ? order by pos", (device, after)):
            yield dict(pos=pos, sender=sender, text=text)
    def ring(self, device):
        line = self.online.get(device)
        if line is None: return                             # not here: the row stays, nothing else to do
        for note in self.waiting(device, self.rung.get(line, 0)):
            put(line, type="DELIVER", **note); self.rung[line] = note["pos"]
    def take_out(self, device, pos):
        with self.db: self.db.execute("delete from mailbox where device = ? and pos <= ?", (device, pos))
    def on(self, me, line, frame):
        if frame["type"] == "SEND":
            with self.db: tick, receivers = self.store(me, frame)       # the end of "with" is the commit
            put(line, type="SENT", **tick)
            for device in receivers: self.ring(device)
        elif frame["type"] == "HELLO": self.take_out(me, frame["have"]); self.ring(me)
        elif frame["type"] == "ACK": self.take_out(me, frame["pos"])

class Phone(step1.Phone):
    def __init__(self, name, port): super().__init__(name, port); self.have, self.ticks = 0, 0
    async def connect(self): await super().connect(have=self.have)
    def show(self, frame): self.screen.append(frame["text"])
    def on(self, frame):
        if frame["type"] == "SENT": self.ticks += 1
        if frame["type"] == "DELIVER":
            self.show(frame); self.have = frame["pos"]      # keep it first ...
            put(self.line, type="ACK", pos=self.have)       # ... then say so

def rows(server): return server.db.execute("select count(*) from mailbox").fetchone()[0]

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); ana.send("rui", "Bring a cake")
    await until(lambda: ana.ticks == 1)
    print("Rui is away.  Ana's ticks:", ana.ticks, "| rows in the mailbox:", rows(server))
    await rui.connect(); await until(lambda: rows(server) == 0)
    print("Rui is back.  His screen:", rui.screen, "| rows in the mailbox:", rows(server))

if __name__ == "__main__": asyncio.run(main())
