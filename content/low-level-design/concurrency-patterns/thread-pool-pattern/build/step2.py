# Step 2: a pool with any number of clerks, and an end. Run: python3 step2.py
import sys
import threading
import time
from collections import deque


class Pool:
    def __init__(self, clerks):
        if clerks < 1:
            raise ValueError("an office needs at least one clerk")
        self.tray, self.busy, self.open = deque(), 0, True
        self.news = threading.Condition()
        self.clerks = [threading.Thread(target=self.work, name=f"clerk-{i + 1}", daemon=True) for i in range(clerks)]
        for clerk in self.clerks:
            clerk.start()

    def submit(self, job):
        with self.news:
            if not self.open:
                raise RuntimeError("the office is closed")
            self.tray.append(job)
            self.news.notify()

    def work(self):
        while True:
            with self.news:
                while not self.tray and self.open:
                    self.news.wait()
                if not self.tray:
                    return                      # closed, and nothing is left: go home
                job = self.tray.popleft()
                self.busy += 1
            try:
                job()
            except BaseException as error:      # a bad file doesn't send the clerk home
                print(f"{threading.current_thread().name}: {error!r}", file=sys.stderr)
            finally:
                with self.news:
                    self.busy -= 1

    def close(self):
        with self.news:
            self.open = False                   # nothing new ...
            self.news.notify_all()
        for clerk in self.clerks:
            clerk.join()                        # ... and we wait until all that's here is done


if __name__ == "__main__":
    pool, count, seen = Pool(8), threading.Lock(), []
    now = most = 0

    def file():
        global now, most
        with count:
            now += 1
            most = max(most, now)
            seen.append(threading.current_thread().name)
        time.sleep(0.05)                        # 5 ms of talking and 45 of music, here all of it asleep
        with count:
            now -= 1

    for _ in range(100):
        pool.submit(file)
    pool.close()
    print(f"{len(seen)} files, {len(set(seen))} clerks, never more than {most} files at once")
    try:
        pool.submit(file)
    except RuntimeError as error:
        print("file 101:", error)
