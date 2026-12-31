# Step 1: a log with numbers. A copy is what you get by applying every line, in order.
import os, tempfile

class Server:
    def __init__(self, folder, name):
        self.name, self.path = name, os.path.join(folder, name + ".log")
        self.accounts, self.last = {}, 0                    # the data, and the number of the last line in it
        open(self.path, "a").close()

    def lines(self, start):                                 # every line of the log file from this number on
        with open(self.path) as f:
            return [l for l in f if int(l.split()[0]) >= start]

    def add(self, line):                                    # first the log, then the data
        with open(self.path, "a") as f:
            f.write(line); f.flush(); os.fsync(f.fileno())
        self.apply(line)

    def apply(self, line):
        number, account, balance = line.split()
        assert int(number) == self.last + 1, f"{self.name} is at {self.last} and can't apply line {number}"
        self.accounts[account], self.last = balance, int(number)

    def write(self, account, balance):                      # only the leader is asked to do this
        self.add(f"{self.last + 1} {account} {balance}\n")

    def copy_from(self, other):                             # "I'm at 38, give me everything from 39 on"
        for line in other.lines(self.last + 1): self.add(line)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F1 = Server(folder, "L"), Server(folder, "F1")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        F1.copy_from(L)
        L.write("ana", "400.00")
        print("L  is at", L.last, L.accounts)
        print("F1 is at", F1.last, F1.accounts)
        F1.copy_from(L)
        print("F1 is at", F1.last, F1.accounts)
