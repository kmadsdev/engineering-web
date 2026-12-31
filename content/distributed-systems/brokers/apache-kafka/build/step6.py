# Step 6: two other stations copy the folder. They're readers too. Ragnhild's thank-you waits until both have her sheet.
import os, sys, tempfile, threading, time
from step1 import birds, sheet
from step2 import Folder
from step3 import NO, OK, Line
from step5 import Patient, Reader


class Leader(Patient):
    def __init__(self, home, copies=(b"island", b"lighthouse")):
        self.has = {c: 0 for c in copies}                                 # up to which number each copy has everything
        super().__init__(home)

    def limit(self, n):                                                   # the high watermark
        return min([self.folders[n].next, *self.has.values()])

    def put(self, n, wait, raw):
        code, first, why = super().put(n, wait, raw)
        if code == OK:
            with self.news[n]:
                need = first + int.from_bytes(raw[8:10], "big")
                if not self.news[n].wait_for(lambda: self.limit(n) >= need, wait / 1000):
                    return NO, -1, b"no answer from the copies in time. Nobody knows yet whether it will count"
        return code, first, why

    def fetch(self, n, number, wait, who):
        if who not in self.has:
            return super().fetch(n, number, wait, who)
        with self.news[n]:                                                # a copy asks from 48 on: so it has everything below 48
            self.has[who] = number
            self.news[n].notify_all()
            self.news[n].wait_for(lambda: self.folders[n].next > number, wait / 1000)
            return OK, self.folders[n].next, self.folders[n].read(number)


class Copy:
    def __init__(self, port, name, home):
        self.folder, self.line, self.name, self.on = Folder(os.path.join(home, "17")), Line(port), name, True
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def run(self):
        while self.on:
            try:
                _, raw = self.line.ask(b"F", 17, self.folder.next, 200, self.name)
            except (OSError, ValueError):
                return
            at = 0
            while at < len(raw) and self.on:                              # sheet by sheet, the same bytes with the same stamp
                size = 18 + int.from_bytes(raw[at + 10:at + 14], "big")
                self.folder.put(raw[at:at + size])
                at += size

    def stop(self):
        self.on = False
        self.thread.join()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
        jarle = Leader(a)
        island, lighthouse = Copy(jarle.port, b"island", b), Copy(jarle.port, b"lighthouse", c)
        post, wendell = Line(jarle.port), Reader(jarle.port, "Mr. Wendell")
        for n in range(3):
            post.ask(b"P", 17, wait=20000, raw=sheet([f"gull {n * 16 + i}" for i in range(16)]))
        print("3 thank-yous. Island and lighthouse have", island.folder.next, "and", lighthouse.folder.next, "birds")
        files = [open(os.path.join(d, "17"), "rb").read() for d in (a, b, c)]
        print("the three files are the same, byte for byte:", files[0] == files[1] == files[2])
        lighthouse.stop()
        try:
            post.ask(b"P", 17, wait=500, raw=sheet(["the eagle"]))
        except ValueError as no:
            print("the lighthouse sleeps:", no)
        print("Jarle has", jarle.folders[17].next, "birds. Mr. Wendell gets", wendell.fetch(), "of them")
