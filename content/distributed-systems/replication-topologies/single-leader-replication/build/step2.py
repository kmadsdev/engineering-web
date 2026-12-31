# Step 2: F1 loses its power in the middle of a line, and goes on where it stopped.
import os, tempfile
from step1 import Server as Before

class Server(Before):
    def __init__(self, folder, name):
        super().__init__(folder, name)
        with open(self.path, "rb+") as f:                   # a line without its end was never finished: cut it off
            whole = f.read().rfind(b"\n") + 1
            self.cut = f.seek(0, 2) - whole
            f.truncate(whole)
        for line in super().lines(1): self.apply(line)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F1 = Server(folder, "L"), Server(folder, "F1")
        for n in range(1, 39): L.write("ana", f"{n}.00")
        F1.copy_from(L)
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        with open(F1.path, "a") as f: f.write("39 ana 50")  # the power fails here
        F1 = Server(folder, "F1")                           # switched on again: it only has its file
        print("F1 cuts off", F1.cut, "bytes, is at", F1.last, "and asks from", F1.last + 1)
        F1.copy_from(L)
        print("F1 is at", F1.last, F1.accounts, "| same as L:", F1.accounts == L.accounts)
