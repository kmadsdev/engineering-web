# Step 4: the notebook gets a last page, and a rule for crossing out. An evening of 501 guests.
from step1 import APPS, ORDERS, OUT, Packet
from step2 import SecurityGroup

class Door(SecurityGroup):
    def __init__(self, into, out, pages, idle):
        super().__init__(into, out)
        self.pages, self.idle, self.turned_away = pages, idle, 0

    def judge(self, way, p, now=0):
        for line in [l for l, seen in self.notebook.items() if now - seen >= self.idle]:
            del self.notebook[line]                       # too long without a sign
        known = p[:5] in self.notebook or (p.proto, p.dst, p.dport, p.src, p.sport) in self.notebook
        if not known and len(self.notebook) >= self.pages:
            self.turned_away += 1                         # full: the list isn't even read
            return None
        return super().judge(way, p, now)

def guest(n, flag="SYN"):                     # guest n has a parking spot of their own
    return Packet("tcp", "10.40.12.7", 32768 + n, ORDERS, 5432, flag)

def clock(s): return f"{(17 + s // 3600) % 24:02}:{s % 3600 // 60:02}"

def evening(idle, words):
    door = Door([(APPS, 5432, 5432)], OUT, pages=500, idle=idle)
    print(words)
    for n in range(1, 502):                   # 125 guests an hour, one every 28.8 s
        now = int((n - 1) * 28.8)
        verdict = door.judge("in", guest(n), now)
        if n in (1, 125, 250, 500, 501):
            print(f"  {clock(now)}  guest {n:<4}{verdict or 'NOTHING, no word':<17}{len(door.notebook):>4} lines")
    return door

if __name__ == "__main__":
    evening(5 * 24 * 3600, "Nobody is crossed out for 5 days")
    door = evening(2 * 3600, "Crossed out after 2 hours without a sign")
    late = 4 * 3600 + 60
    print("  21:01  guest 1 says 'me again':", door.judge("in", guest(1, "query"), late) or "NOTHING, no word")
    print("  21:01  guest 1 starts anew:    ", door.judge("in", guest(1), late))
    assert 125 * 4 == 500 and 125 * 2 == 250
