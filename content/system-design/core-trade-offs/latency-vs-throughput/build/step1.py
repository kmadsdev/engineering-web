# Step 1: a ride for everybody. A minute on the mountain is 20 ms here. Run: python3 step1.py
import os, queue, sys, tempfile, threading, time
MINUTE, RIDE, DOOR = 0.020, 0.200, 0.00067     # ten minutes of ride, two seconds at the door
EVENING = [(0, "Pilar"), (2, "Enzo"), (4, "Mei")] + [(7, f"family, {i} of 5") for i in range(1, 6)]
MORNING = [(i / 4, "guest") for i in range(240)]                    # four a minute for an hour
now = time.monotonic

class Row:
    def __init__(self, name): self.name, self.came, self.up = name, now(), None

class Log:                                     # a file on a drive that's as slow as a cable car
    def __init__(self): self.file, self.rides = tempfile.NamedTemporaryFile("w"), 0
    def ride(self, rows):
        time.sleep(RIDE + DOOR * len(rows))
        self.file.write("".join(row.name + "\n" for row in rows))
        self.file.flush(); os.fsync(self.file.fileno())             # the flush: the drive has the rows
        self.rides += 1
        for row in rows: row.up = now()        # only now may anybody say "saved"

def writer(line, log):
    while True:
        row = line.get()
        if row is None: return                 # closing time
        log.ride([row])

def run(writer, people, closing=45):
    line, log, rows, start = queue.Queue(), Log(), [], now()
    at_work = threading.Thread(target=writer, args=(line, log)); at_work.start()
    for minute, name in people:
        time.sleep(max(0, start + minute * MINUTE - now()))
        rows.append(Row(name)); line.put(rows[-1])
    if people is EVENING: time.sleep(max(0, start + closing * MINUTE - now()))
    in_time = [row.up for row in rows]         # who is up at closing time?
    line.put(None); at_work.join()
    if people is EVENING:
        for row, up in zip(rows, in_time):
            clock = f"up at 18:{int((up - start) / MINUTE):02}, {1000 * (up - row.came):4.0f} ms after coming" if up else "not up yet at 18:45"
            print(f"{1000 * (row.came - start):4.0f} ms  {row.name:15} {clock}")
    else:
        waits = [1000 * (row.up - row.came) for row in rows]
        print(f"240 guests: mean {sum(waits) / 240:.0f} ms, slowest {max(waits):.0f} ms")
    print("rides:", log.rides)

if __name__ == "__main__": run(writer, EVENING)
