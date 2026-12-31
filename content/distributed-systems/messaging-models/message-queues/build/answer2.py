# Exercise 2: a job of 500 ms under a deadline of 200 ms. The worker moves its deadline while it works.
import time
from step1 import new_rack
from step4 import TimedRack

class PatientRack(TimedRack):
    DEADLINE = 0.2

    def extend(self, slip):                           # refused if somebody else has a newer tag
        return self.db.execute("UPDATE slips SET until = ? WHERE id = ? AND tags = ?",
                               (time.time() + self.DEADLINE, slip[0], slip[2])).rowcount == 1

if __name__ == "__main__":
    for patient in (False, True):
        rack = new_rack(PatientRack)
        rack.put("statement")
        slip, stolen = rack.take("A"), None
        for part in range(10):                        # ten parts of 50 ms
            time.sleep(0.05)
            if patient:
                rack.extend(slip)
            stolen = stolen or rack.take("B")         # B asks all the time
        print("with extend" if patient else "without    ", "| B got it too:", bool(stolen), "| A's done counts:", rack.done(slip))
