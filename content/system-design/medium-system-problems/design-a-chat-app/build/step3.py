# Step 3: the number on the note. A tick gets lost, and Ana sends again. Run: python3 step3.py   or   step3.py forgetful
import asyncio, os, sys, tempfile, uuid
import step2
from step1 import put, until

class Server(step2.Server):
    TABLES = step2.Server.TABLES + "create table if not exists seen(sender text, id text, primary key(sender, id));"
    remember, lose_ticks = True, 0                          # lose_ticks: so many ticks never reach the phone
    def store(self, me, frame):
        tick = dict(id=frame["id"])
        if self.db.execute("select 1 from seen where sender = ? and id = ?", (me, frame["id"])).fetchone():
            return tick, []                                 # I know this one: nod again, ring nobody
        if self.remember: self.db.execute("insert into seen values(?,?)", (me, frame["id"]))
        return tick, super().store(me, frame)[1]
    def on(self, me, line, frame):
        if frame["type"] == "SEND" and self.lose_ticks:
            self.lose_ticks -= 1
            with self.db: _, receivers = self.store(me, frame)
            for device in receivers: self.ring(device)
        else: super().on(me, line, frame)

class Phone(step2.Phone):
    def __init__(self, name, port): super().__init__(name, port); self.outbox = {}
    def send(self, to, text, **more):
        note = dict(id=str(uuid.uuid4()), to=to, text=text, **more)     # the ID is made once, before the first try
        self.outbox[note["id"]] = note; put(self.line, type="SEND", **note)
    def send_again(self):
        for note in self.outbox.values(): put(self.line, type="SEND", **note)
    def on(self, frame):
        super().on(frame)
        if frame["type"] == "SENT": self.outbox.pop(frame["id"], None)

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    server.remember, server.lose_ticks = "forgetful" not in sys.argv, 1
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); await rui.connect()
    ana.send("rui", "Bring a cake"); await until(lambda: rui.screen and step2.rows(server) == 0)
    print("first try:   Rui has", rui.screen, "| Ana's ticks:", ana.ticks)
    ana.send_again(); await until(lambda: ana.ticks == 1); await asyncio.sleep(0.2)
    print("second try:  Rui has", rui.screen, "| Ana's ticks:", ana.ticks)

if __name__ == "__main__": asyncio.run(main())
