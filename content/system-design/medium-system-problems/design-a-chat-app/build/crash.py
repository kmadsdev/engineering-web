# Break it: the server is killed at the worst moments, then started again on the same file. Run: python3 crash.py
import asyncio, os, signal, subprocess, sys, tempfile
import step3
from step1 import put, until

def die(): os.kill(os.getpid(), signal.SIGKILL)             # no clean end, no last words

class Fragile(step3.Server):
    where = "never"
    def on(self, me, line, frame):
        if frame["type"] == "SEND" and self.where != "never":
            if self.where == "a tick before the commit": put(line, type="SENT", id=frame["id"]); die()
            tick, receivers = self.store(me, frame)
            if self.where == "before the commit": die()
            self.db.commit()
            if self.where == "after the commit": die()
            put(line, type="SENT", **tick)
            for device in receivers: self.ring(device)
        elif frame["type"] == "ACK" and self.where == "when the ACK arrives": die()
        else: super().on(me, line, frame)

class Hasty(step3.Phone):                                   # says "I have it" first, and then its battery dies
    def on(self, frame):
        if frame["type"] == "DELIVER": self.have = frame["pos"]; put(self.line, type="ACK", pos=self.have)
        else: super().on(frame)

def start(path, where):
    p = subprocess.Popen([sys.executable, __file__, "serve", path, where], stdout=subprocess.PIPE, text=True)
    return p, int(p.stdout.readline())

async def serve(path, where):
    server = Fragile(path); server.where = where
    print(await server.start(), flush=True); await asyncio.Event().wait()

async def evening(where, rui_type=step3.Phone):
    path = os.path.join(tempfile.mkdtemp(), "chat.db")
    p, port = start(path, where)
    ana, rui = step3.Phone("ana", port), rui_type("rui", port)
    await rui.connect(); await ana.connect(); ana.send("rui", "Bring a cake")
    if where != "never":
        await until(lambda: p.poll() is not None and ana.task.done() and rui.task.done())     # the server is dead
        p.stdout.close(); p, port = start(path, "never"); ana.port = rui.port = port
        await rui.connect(); await ana.connect(); ana.send_again()
    await until(lambda: ana.ticks); await asyncio.sleep(0.3)
    ana.task.cancel(); rui.task.cancel(); p.kill(); p.wait(); p.stdout.close()
    return ana.ticks, len(rui.screen)

async def main():
    def report(name, ticks, times): print(f"{name:32}{'yes' if ticks else 'no':>12}{times:>13} x")
    print(f"{'the server dies ...':32}{'Ana: a tick':>12}{'Rui reads it':>15}")
    for where in ("never", "before the commit", "after the commit", "when the ACK arrives"):
        report(where, *await evening(where))
    print("two mistakes:")
    report("a tick before the commit", *await evening("a tick before the commit"))
    report("ACK before it's stored", *await evening("never", Hasty))

if __name__ == "__main__": asyncio.run(serve(*sys.argv[2:]) if "serve" in sys.argv else main())
