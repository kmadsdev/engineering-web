# Step 2: workers are programs of their own, and they share one rack.
import time
from multiprocessing import Process
from step1 import Rack, new_rack

def worker(name, start, seconds, kind=Rack):
    say = lambda words: print(f"{1000 * (time.time() - start):5.0f} ms  {name} {words}", flush=True)
    rack = kind()
    time.sleep(max(0, start - time.time() + (0.03 if name == "B" else 0)))    # A looks first
    while time.time() < start + seconds:
        slip = rack.take(name)
        if not slip:
            time.sleep(0.005)                         # nothing ready: look again in 5 ms
            continue
        job, tag = slip[1], f", tag {slip[2]}" if len(slip) > 2 else ""
        say(f"takes {job}{tag}")
        time.sleep(0.150)                             # draw the receipt as a PDF
        time.sleep(0.040)                             # hand it to the mail server
        say(f"has mailed {job}")
        time.sleep(0.010)
        say(f"throws slip {job} away" if rack.done(slip) else f"is too late with {job}{tag}: refused")

def run(jobs, seconds, kind=Rack, meanwhile=lambda a, start: None):
    rack, start = new_rack(kind), time.time() + 0.5   # half a second for the workers to start up
    a, b = (Process(target=worker, args=(name, start, seconds, kind)) for name in "AB")
    a.start(), b.start()
    time.sleep(start - 0.02 - time.time())
    for job in jobs:
        rack.put(job)
    print(f"{1000 * (time.time() - start):5.0f} ms  saved: {rack.show()}", flush=True)
    meanwhile(a, start)
    b.join(), a.join()
    print("at the end the rack is:", rack.show())

if __name__ == "__main__":
    run(["7001", "7002", "7003", "7004"], 0.6)
