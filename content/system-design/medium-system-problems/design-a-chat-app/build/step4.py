# Step 4: one counter per conversation. Two people type at once, and one clock is wrong. Run: python3 step4.py
import asyncio, os, tempfile
import step3
from step1 import until

class Server(step3.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists seen(sender text, id text, seq int, primary key(sender, id));
        create table if not exists conversation(name text primary key, last_seq int);
        create table if not exists mailbox(device text, pos int, conv text, seq int, sender text, clock text, text text,
                                           primary key(device, pos));"""
    def receivers(self, me, frame): return [frame["to"]]
    def conv(self, me, frame): return "+".join(sorted([me, frame["to"]]))
    def store(self, me, frame):
        old = self.db.execute("select seq from seen where sender = ? and id = ?", (me, frame["id"])).fetchone()
        if old: return dict(id=frame["id"], seq=old[0]), []            # the old number, not a new one
        conv = self.conv(me, frame)
        self.db.execute("insert or ignore into conversation values(?, 0)", (conv,))
        self.db.execute("update conversation set last_seq = last_seq + 1 where name = ?", (conv,))
        seq = self.db.execute("select last_seq from conversation where name = ?", (conv,)).fetchone()[0]
        self.db.execute("insert into seen values(?,?,?)", (me, frame["id"], seq))
        self.keep(me, frame, conv, seq)
        return dict(id=frame["id"], seq=seq), self.receivers(me, frame)
    def keep(self, me, frame, conv, seq):
        for d in self.receivers(me, frame):
            self.db.execute("insert into mailbox values(?,?,?,?,?,?,?)",
                            (d, self.next_pos(d), conv, seq, me, frame["clock"], frame["text"]))
    def waiting(self, device, after):
        for row in self.db.execute("select pos, conv, seq, sender, clock, text from mailbox where device = ? and pos > ?"
                                   " order by pos", (device, after)):
            yield dict(zip(("pos", "conv", "seq", "sender", "clock", "text"), row))

class Phone(step3.Phone):
    def show(self, frame): self.screen.append((frame["seq"], frame["clock"], frame["sender"], frame["text"]))
    def on(self, frame):
        if frame["type"] == "SENT" and frame["id"] in self.outbox:     # my own text gets its number with the tick
            self.show(dict(self.outbox[frame["id"]], seq=frame["seq"], sender=self.name))
        super().on(frame)

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); ana.send("rui", "Bring a cake", clock="14:15:23"); await until(lambda: ana.ticks == 1)
    await rui.connect(); rui.send("ana", "Where are you?", clock="14:12:10")      # typed before, on a slow clock
    await until(lambda: len(ana.screen) == len(rui.screen) == 2)
    for name, column in (("clock", 1), ("number", 0)):
        print(f"sorted by {name}:")
        for m in sorted(ana.screen, key=lambda m: m[column]): print(f"   {m[0]}  {m[1]}  {m[2]}: {m[3]}")
    print("both screens equal:", sorted(ana.screen) == sorted(rui.screen))

if __name__ == "__main__": asyncio.run(main())
