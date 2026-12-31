# Step 5: break it. What if the log says what to do, and not what came out?
import random, sys

class Server:
    def __init__(self, name): self.dice, self.ana, self.last = random.Random(name), 500, 0
    def run(self, line):
        number, what, value = line.split()
        if what == "bonus": self.ana += self.dice.randint(1, 6)     # each server throws its own dice
        if what == "pays": self.ana -= int(value)
        if what == "has": self.ana = int(value)                     # the result, as the leader computed it
        self.last = int(number)

def compare(title, log):
    L, F1 = Server("L"), Server("F1")
    for line in log: L.run(line)
    for line in log[:2]: F1.run(line)
    F1.run(log[1])                                          # F1 died before it noted "line 2 is done", so it does it again
    for line in log[2:]: F1.run(line)
    print(f"{title:<12} L: line {L.last}, Ana has {L.ana}   F1: line {F1.last}, Ana has {F1.ana}")
    return L.ana == F1.ana

L, rows = Server("L"), []
statements = ["1 bonus dice", "2 pays 100", "3 bonus dice"]
for line in statements: L.run(line); rows.append(f"{line.split()[0]} has {L.ana}")
print("statements:", statements); print("rows:      ", rows)
assert not compare("statements", statements)
assert compare("rows", rows)
