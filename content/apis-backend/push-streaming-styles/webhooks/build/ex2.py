"""Exercise 2: worker A falls asleep with a slip in its hand. B takes over and delivers. Then A wakes up."""
import time
import step4
from step2 import connect, new_db, note, order_paid
from step3 import wait_for
step4.LEASE = 0.2

def careless(db, slip, attempt, heard):
    db.execute("UPDATE deliveries SET state = 'waiting', next_at = ?, heard = ? WHERE id = ?", (time.time(), heard, slip))

for write in (careless, note):
    folder, path = new_db(); a, b = connect(path), connect(path)
    a.execute("INSERT INTO endpoints VALUES (1, 'Bo', 'http://not-called.example/')")
    order_paid(a, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    old = step4.claim(a)
    assert step4.claim(b) is None                            # as long as the lease holds, B gets nothing
    wait_for(lambda: a.execute("SELECT lease_until < ? FROM deliveries", (time.time(),)).fetchone()[0])
    new = step4.claim(b)
    note(b, new[0], new[1], 200)
    write(a, old[0], old[1], "no answer")
    print(f"{write.__name__:9} A had attempt {old[1]}, B attempt {new[1]}. The slip says:", *a.execute("SELECT state, heard FROM deliveries").fetchone())
