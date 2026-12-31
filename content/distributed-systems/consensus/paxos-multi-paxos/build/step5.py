# Step 5: from one decision to a log. One promise covers all slots, and a new leader closes the gaps. Run: python3 step5.py
class LogAcceptor:
    def __init__(self, name):
        self.name, self.promised, self.log = name, 0, {}         # log: slot -> (number, command)

    def prepare(self, n, first):                                 # one first call for this slot and all later ones
        if n <= self.promised:
            return None
        self.promised = n
        return {slot: entry for slot, entry in self.log.items() if slot >= first}

    def accept(self, n, slot, command):
        if n < self.promised:
            return False
        self.promised = n
        self.log[slot] = (n, command)
        return True


class Leader:
    def __init__(self, name, n):
        self.name, self.n = name, n

    def take_over(self, first, reachable):
        answers = [r for r in (a.prepare(self.n, first) for a in reachable) if r is not None]
        if len(answers) < 3:
            return print(f"{self.name}: only {len(answers)} promises for number {self.n}")
        last = max((slot for r in answers for slot in r), default=first - 1)
        print(f"{self.name}: number {self.n} promised by {len(answers)} for slot {first} and all later ones")
        for slot in range(first, last + 1):
            seen = [r[slot] for r in answers if slot in r]
            command = max(seen)[1] if seen else "no-op"          # the entry with the highest number, or an empty one
            self.send(slot, command, reachable, "seen, goes on" if seen else "gap")
        self.next = last + 1

    def send(self, slot, command, to, why="new"):
        yes = sum(a.accept(self.n, slot, command) for a in to)
        print(f"  slot {slot}: {command:5}  {why:13}  accepted by {yes} of 5" + ("  chosen" if yes >= 3 else ""))


if __name__ == "__main__":
    s1, s2, s3, s4, s5 = group = [LogAcceptor(f"S{i}") for i in range(1, 6)]
    old = Leader("P1", 1)
    old.take_over(81, group)
    print("P1 sends four commands at once. Most packets are lost, and then it's gone")
    old.send(81, "T1", [s1, s2, s3])
    old.send(82, "T2", [s1])
    old.send(83, "T3", [s4])
    old.send(84, "T4", [])
    new = Leader("P2", 2)
    new.take_over(81, [s2, s3, s4])                              # S1 and S5 don't answer
    new.send(new.next, "T5", group)
    new.send(new.next + 1, "T2", group)                          # its client got no answer and asks again
    print(f"P1 is back: {s2.accept(1, 86, 'T6')}, S2 has promised number {s2.promised}")
    print("slot   " + "  ".join(f"{a.name:9}" for a in group))
    for slot in range(81, 86):
        print(f"{slot:4}   " + "  ".join("{:9}".format("{1} ({0})".format(*a.log[slot]) if slot in a.log else "-") for a in group))
    assert [s3.log[s][1] for s in range(81, 86)] == ["T1", "no-op", "T3", "T5", "T2"]
