# Step 3: leaves when it's full, or five minutes after the first one came. Run: python3 step3.py   or   step3.py morning
import queue, sys
from step1 import EVENING, MINUTE, MORNING, now, run

def fill(line, size=60, limit=5 * MINUTE):
    row = line.get()                           # sleep until somebody comes
    batch = []
    while row is not None:
        batch.append(row)
        if len(batch) == size: return batch
        left = batch[0].came + limit - now()   # the clock runs since the first one CAME
        try: row = line.get(timeout=max(0, left))
        except queue.Empty: return batch
    line.put(None)                             # closing time, for the next call too
    return batch

def writer(line, log):
    while True:
        batch = fill(line)
        if not batch: return
        log.ride(batch)

if __name__ == "__main__": run(writer, MORNING if "morning" in sys.argv else EVENING)
