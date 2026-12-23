# Step 4: several cabins on the way at the same time. Run: python3 step4.py 2   or   step4.py 4 morning
import sys, threading
from step1 import EVENING, MORNING, run
from step3 import fill

def writer(line, log):
    free, under_way = threading.Semaphore(cabins), []
    while True:
        free.acquire()                         # first a cabin at the bottom, then its passengers
        batch = fill(line)
        if not batch: break
        def go(batch=batch): log.ride(batch); free.release()
        under_way.append(threading.Thread(target=go)); under_way[-1].start()
    for ride in under_way: ride.join()

if __name__ == "__main__":
    cabins = int(sys.argv[1])
    run(writer, MORNING if "morning" in sys.argv else EVENING)
