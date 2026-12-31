# Exercise 4: Figure 8 of the paper. Entry 2 of term 2 is on three of five disks, and still not safe.
from step1 import Server

for own_term_entry in (False, True):
    s = {}
    for name, terms in (("S1", [1, 2]), ("S2", [1, 2]), ("S3", [1, 2]), ("S4", [1]), ("S5", [1, 3])):
        s[name] = Server(name)
        s[name].term, s[name].log = 4, [(0, "")] + [(t, "x") for t in terms]
        if own_term_entry and name in ("S1", "S2", "S3"):
            s[name].log.append((4, "x"))              # S1 also copied an entry of its own term 4
    copies = sum(len(x.log) > 2 and x.log[2][0] == 2 for x in s.values())
    yes = [n for n in ("S2", "S3", "S4", "S5") if s[n].vote(5, "S5", s["S5"].last())]    # S1 has crashed
    result = "leads and overwrites entry 2" if len(yes) >= 3 else "can't lead"
    print(f"entry of term 4 on a majority: {own_term_entry!s:5}  copies of entry 2: {copies}  "
          f"S5 gets {len(yes)} votes and {result}")
