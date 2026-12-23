# The answers to the exercises. Run: python3 answers.py 1   (2, 3, 4)
import asyncio, os, sys, tempfile
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import step1, step2, step3
from step1 import put, until

def one():                                                  # an app with 5 M daily users
    share = 5 / 500
    phones, out = 100e6 * share, 749_474 * share
    print(f"{phones:,.0f} connections = {phones * 31.6e3 / 1e9:.1f} GB, {out:,.0f} messages/s out, {156_463 * share:,.0f} logins/s")
    print(f"one of two gateways dies: {phones / 2:,.0f} phones at 10,000 logins/s = {phones / 2 / 10_000:.0f} s")

class ForDevices(step3.Server):                             # a note for Rui goes into the box of each of his devices
    def store(self, me, frame):
        tick, new = super().store(me, dict(frame, to="rui.0"))
        if new: self.db.execute("insert into mailbox values(?,?,?,?)", ("rui.1", self.next_pos("rui.1"), me, frame["text"]))
        return tick, ["rui.0", "rui.1"] if new else []

async def two():                                            # Rui's tablet is on, his phone is off until later
    for name, kind, devices in (("a mailbox per person", step3.Server, ("rui", "rui")), ("a mailbox per device", ForDevices, ("rui.0", "rui.1"))):
        server = kind(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
        ana, phone, tablet = step3.Phone("ana", port), step3.Phone(devices[0], port), step3.Phone(devices[1], port)
        await ana.connect(); await tablet.connect(); ana.send("rui", "Bring a cake")
        await until(lambda: tablet.screen); tablet.line.close(); await until(lambda: len(server.online) == 1)
        await phone.connect(); await asyncio.sleep(0.2)
        print(f"{name}: tablet {tablet.screen}, phone {phone.screen}")

class Careless(step3.Server):                               # an old line ends, and the name goes, whoever has it now
    async def connection(self, reader, line):
        await super().connection(reader, line)
        if not self.keep_name: self.online.pop("rui", None)
    keep_name = False

async def three():                                          # connection 71 dies after connection 72 has begun
    for name, careful in (("delete the name", False), ("delete only if it's still my line", True)):
        server = Careless(os.path.join(tempfile.mkdtemp(), "chat.db")); server.keep_name = careful; port = await server.start()
        ana, rui = step3.Phone("ana", port), step3.Phone("rui", port)
        await ana.connect(); await rui.connect(); await until(lambda: len(server.online) == 2); old = rui.line
        new = server.online["rui"]; await rui.connect(); await until(lambda: server.online["rui"] is not new)
        old.close(); await asyncio.sleep(0.2)
        ana.send("rui", "Bring a cake"); await until(lambda: ana.ticks); await asyncio.sleep(0.2)
        print(f"{name}: register says {sorted(server.online)}, Rui's screen {rui.screen}, rows that wait {step2.rows(server)}")

def four():                                                 # 44 gateways instead of 150, and a region dies
    import storm
    storm.PHONES = int(100e6 / 3 / (44 * 2 / 3))
    print(f"{storm.PHONES:,} phones per gateway / 10,000 a second = {storm.PHONES / 10_000:.0f} s at best")
    for window in (30, 120):
        curve, longest, wasted = storm.storm(first=window, patience=10, again=storm.double, seconds=900)
        done = next((f"all after {t / 10:.0f} s" for t, b in enumerate(curve, 1) if b == storm.PHONES), "not all after 900 s")
        print(f"random in {window:3} s: {curve[1199] / storm.PHONES:.0%} back after 120 s, {done}, {wasted:,} logins wasted")

if __name__ == "__main__":
    job = (one, two, three, four)[int(sys.argv[1]) - 1]()
    if job: asyncio.run(job)
