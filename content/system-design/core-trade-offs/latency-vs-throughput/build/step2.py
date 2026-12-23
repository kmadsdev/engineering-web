# Step 2: leaves when it's full. Run: python3 step2.py   or   step2.py morning
import sys
from step1 import EVENING, MORNING, run

def writer(line, log, size=60):
    batch = []
    while True:
        row = line.get()
        if row is None: break
        batch.append(row)
        if len(batch) == size: log.ride(batch); batch = []
    if batch: log.ride(batch)                  # closing time: never drop what's still waiting

if __name__ == "__main__": run(writer, MORNING if "morning" in sys.argv else EVENING)
