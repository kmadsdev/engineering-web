# Exercise 5: a caller restarts and has forgotten which numbers it used. The acceptors answer repeated questions.
from step1 import Acceptor, pick


class Patient(Acceptor):
    def prepare(self, n):                        # < instead of <=: "you've asked me that already, here's my answer again"
        if n < self.promised:
            return ("no", self.promised)
        self.promised = n
        return ("promise", self.ballot, self.value)


s1, s2, s3, s4, s5 = group = [Patient(f"S{i}") for i in range(1, 6)]
for s in (s1, s2, s3):
    s.prepare(1)
s1.accept(1, "T1")                               # the packets to S2 and S3 are late
value = pick([s.prepare(1) for s in (s2, s3, s4)], "T7")    # after the restart: number 1 again, another wish
print("number 1, second life:", value, [s.accept(1, value)[0] for s in (s2, s3, s4)], "-> chosen")
print("late packets of the first life:", [s.accept(1, "T1")[0] for s in (s2, s3)])
print("on the disks:", ", ".join(f"{s.name} {s.value} under {s.ballot}" for s in group if s.value))
assert [s.value for s in group].count("T1") == 3
