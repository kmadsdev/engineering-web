# Step 1: one clerk and one tray. Run: python3 step1.py
import threading
from collections import deque

tray = deque()                          # the files that wait
news = threading.Condition()            # its lock guards the tray, its bell says "there's a new file"
done = threading.Semaphore(0)


def clerk():
    while True:                         # the clerk stays when a file is finished
        with news:
            while not tray:
                news.wait()
            file = tray.popleft()
        file()                          # the work happens outside the lock
        done.release()


threading.Thread(target=clerk, name="Ismet", daemon=True).start()
for number in 1, 2, 3:
    with news:
        tray.append(lambda n=number: print(f"file {n} done by {threading.current_thread().name}"))
        news.notify()
for number in 1, 2, 3:
    done.acquire()
