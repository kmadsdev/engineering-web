import tempfile
from step3 import Machine

with tempfile.TemporaryDirectory() as house:
    job = Machine("job", 1, house)
    for _ in range(60):                             # every minute a machine for 10 seconds of work
        job.start(); job.wait(10); job.stop()
    whole = Machine("whole", 1, house)
    whole.start(); whole.wait(3600); whole.stop()   # one machine that stays the whole hour
    print(f"60 short machines ${job.bill:.4f}, one for the hour ${whole.bill:.4f}")
