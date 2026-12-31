# Step 3: L throws old lines away. A newcomer needs a picture with a number, and L keeps what is still needed.
import json, os, sys, tempfile
from step2 import Server as Before

class Server(Before):
    def __init__(self, folder, name):
        self.folder, self.kept = folder, {}                 # who still needs lines: name -> last line it has
        self.picture = os.path.join(folder, name + ".json")
        self.start = {"after": 0, "accounts": {}}
        if os.path.exists(self.picture):
            with open(self.picture) as f: self.start = json.load(f)
        super().__init__(folder, name)
        self.look_at_picture()

    def look_at_picture(self):                              # begin with the picture, not with line 1
        if self.last < self.start["after"]:
            self.accounts, self.last = dict(self.start["accounts"]), self.start["after"]

    def apply(self, line):
        self.look_at_picture()
        if int(line.split()[0]) > self.last: super().apply(line)

    def lines(self, start):
        found = super().lines(start)
        first = int(found[0].split()[0]) if found else self.last + 1
        if first > start: raise LookupError(f"line {start} is gone, {self.name} begins at {first}")
        return found

    def copy_from(self, other):
        super().copy_from(other)
        if self.name in other.kept: other.kept[self.name] = self.last

    def snapshot(self): return {"after": self.last, "accounts": dict(self.accounts)}

    def clean_up(self, keep=2):                             # keep the last two lines, and all that somebody still needs
        first = min([self.last - keep + 1, *(n + 1 for n in self.kept.values())])
        left = [l for l in Before.lines(self, 1) if int(l.split()[0]) >= first]
        for path, content in ((self.picture, json.dumps(self.snapshot())), (self.path, "".join(left))):
            with open(path + ".new", "w") as f: f.write(content); f.flush(); os.fsync(f.fileno())
            os.replace(path + ".new", path)                 # first the picture is safe, then the lines go
        return len(left)

def newcomer(folder, name, picture):                        # a new server that has nothing but a picture
    with open(os.path.join(folder, name + ".json"), "w") as f: json.dump(picture, f)
    return Server(folder, name)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F2 = Server(folder, "L"), Server(folder, "F2")
        for n in range(1, 31): L.write("ana", f"{n}.00")
        F2.copy_from(L)
        if "slot" in sys.argv: L.kept["F2"] = F2.last       # F2 is away from line 31 on, and L remembers that
        for n in range(31, 39): L.write("ana", f"{n}.00")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        print("L is at", L.last, "and keeps", L.clean_up(), "lines")
        picture = L.snapshot()                              # the photograph, after line 40
        L.write("ana", "400.00")
        try: Server(folder, "F4").copy_from(L)
        except LookupError as e: print("a newcomer without a picture:", e)
        F3 = newcomer(folder, "F3", picture); F3.copy_from(L)
        print("F3 with the picture:", F3.last, F3.accounts)
        try: F2.copy_from(L); print("F2 comes back:", F2.last, F2.accounts, "| L still keeps F2 lines after", L.kept.get("F2"))
        except LookupError as e: print("F2 comes back:", e)
        for old in (L, F3):                                 # everybody survives being switched off and on
            new = Server(folder, old.name); assert (new.last, new.accounts) == (old.last, old.accounts)
