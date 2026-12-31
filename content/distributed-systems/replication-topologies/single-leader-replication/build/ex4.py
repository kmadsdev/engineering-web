# Exercise 4: a follower that waits on purpose saves the data from the cat.
import tempfile
from step3 import Server
with tempfile.TemporaryDirectory() as folder:
    L, F1, late = (Server(folder, n) for n in ("L", "F1", "late"))
    def step(account, balance):
        L.write(account, balance); F1.copy_from(L)          # F1 follows at once
        for line in L.lines(late.last + 1):                 # the late one stays 3 lines behind
            if int(line.split()[0]) <= L.last - 3: late.add(line)
    for n in range(1, 40): step("ana", f"{n}.00")
    step("ana", "500.00"); step("ana", "400.00"); step("ana", "0.00")   # line 42 was a mistake
    print("L ", L.last, L.accounts); print("F1", F1.last, F1.accounts); print("late", late.last, late.accounts)
    for line in L.lines(late.last + 1):                     # replay up to the line before the mistake, and stop
        if int(line.split()[0]) < 42: late.add(line)
    print("late, replayed to 41:", late.last, late.accounts)
