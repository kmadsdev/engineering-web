# Break it: a clerk without the `except` of step 2. Run: python3 lost.py
import sys
import threading
from step2 import Pool


class Fragile(Pool):
    def work(self):
        while True:
            with self.news:
                while not self.tray and self.open:
                    self.news.wait()
                if not self.tray:
                    return
                job = self.tray.popleft()
            job()                               # nobody catches anything here


sys.stderr = sys.stdout                         # one stream, so that the lines keep their order
threading.excepthook = lambda what: print(f"{what.thread.name} is gone: {what.exc_value!r}")
for kind in Fragile, Pool:
    pool = kind(1)
    pool.submit(lambda: 1 / 0)
    pool.submit(lambda: print("the good file is done"))
    pool.close()
    print(f"{kind.__name__}: closed, files left in the tray: {len(pool.tray)}")
