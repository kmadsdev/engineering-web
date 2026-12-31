# Step 4: the switch. It learns from senders. Run: python3 step4.py, or with: move, silence, twins, full
import sys
from step2 import build, read, STATIONS, EVERYBODY
LAPTOP, PRINTER, GATEWAY = STATIONS["laptop"], STATIONS["printer"], "00:00:5e:00:53:01"

class Switch:
    def __init__(self, ports, room=4096, life=300):
        self.ports, self.room, self.life, self.table = ports, room, life, {}

    def receive(self, port, frame, now=0):
        """Returns the ports on which the frame goes out."""
        try:
            to, sender, _, _ = read(frame)
        except ValueError:
            return []                                      # damaged: thrown away here
        if int(sender[:2], 16) & 1:
            return []                                      # a group can't be a sender
        self.table = {m: e for m, e in self.table.items() if now - e[1] < self.life}
        if sender in self.table or len(self.table) < self.room:
            self.table[sender] = (port, now)               # learn, or move, or refresh
        if to in self.table:
            out = self.table[to][0]
            return [] if out == port else [out]
        return [p for p in self.ports if p != port]        # unknown, or for everybody: flood

def say(switch, now, port, sender, to, what):
    out = switch.receive(port, build(to, sender, 0x88B5, b"x"), now)
    where = "nowhere" if not out else f"port {out[0]}" if len(out) == 1 else f"{len(out)} ports: {out}"
    print(f"{now:4} s  port {port}  {sender[-2:]} -> {to[-2:]}  goes to {where:34} {what}")
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "talk"
    s = Switch(range(1, 11))
    if mode != "twins":
        say(s, 0, 3, LAPTOP, PRINTER, "unknown, so everywhere")
        say(s, 0, 8, PRINTER, LAPTOP, "learned from the first frame")
        say(s, 1, 3, LAPTOP, PRINTER, "learned from the answer")
    if mode == "move":                                     # the laptop moves from the small switch at port 3 to port 10
        say(s, 9, 8, PRINTER, LAPTOP, "LOST: port 3 is up, but the laptop is gone")
        say(s, 10, 10, LAPTOP, EVERYBODY, "its first word at the new place")
        say(s, 11, 8, PRINTER, LAPTOP, "found again")
    elif mode == "silence":
        say(s, 300, 3, LAPTOP, PRINTER, "the entry is 300 s old: gone")
    elif mode == "twins":                                  # a second machine with the laptop's address at port 4
        for second in range(0, 20, 10):
            say(s, second, 3, LAPTOP, GATEWAY, "the real laptop asks")
            say(s, second + 5, 4, LAPTOP, GATEWAY, "its twin asks")
            say(s, second + 6, 1, GATEWAY, LAPTOP, "the answer to both")
    elif mode == "full":                                   # Ursel, at port 5, invents 5,000 senders
        for n in range(5000):
            s.receive(5, build(EVERYBODY, "02:00:00:00:" + n.to_bytes(2, "big").hex(":"), 0x88B5, b""), 2)
        print(f"        {len(s.table)} entries, the table is full")
        say(s, 3, 1, GATEWAY, PRINTER, "learned before the flood of names")
        say(s, 4, 8, PRINTER, GATEWAY, "no room for the gateway: port 5 reads along")
    elif mode != "talk":
        sys.exit("modes: move, silence, twins, full")
