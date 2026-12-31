# Step 3: a tray with a limit, and four answers when it's full. Run: python3 step3.py
import threading
from step2 import Pool


class Full(Exception):
    pass


class Office(Pool):
    ANSWERS = "refuse", "caller_runs", "drop_new", "drop_old"

    def __init__(self, clerks, limit, when_full="refuse"):
        if limit < 0 or when_full not in self.ANSWERS:
            raise ValueError("the limit is 0 or more, the answer one of " + ", ".join(self.ANSWERS))
        self.limit, self.when_full = limit, when_full
        super().__init__(clerks)

    def submit(self, job):
        with self.news:
            if not self.open:
                raise RuntimeError("the office is closed")
            free = len(self.clerks) - self.busy             # a free clerk is a place, too
            full = len(self.tray) >= self.limit + free
            out = None
            if full and self.when_full == "drop_old" and self.tray:
                out, full = self.tray.popleft(), False
            if not full:
                self.tray.append(job)
                self.news.notify()
        if full and self.when_full == "caller_runs":
            job()                                           # whoever brings the file does it, outside the lock
        elif full and self.when_full == "drop_new":
            out = job
        elif full:
            raise Full(f"{len(self.clerks)} at work, {self.limit} waiting")
        if out is not None and hasattr(out, "dropped"):
            out.dropped()                                   # step 4 uses this


def day(when_full):
    office, gate, all_in, log = Office(2, 2, when_full), threading.Event(), threading.Semaphore(0), []

    def file(number):
        if threading.current_thread() is threading.main_thread():
            log.append(f"{number} by the customer")
            return
        all_in.release()
        gate.wait()
        log.append(str(number))

    for number in range(1, 7):                              # 2 clerks, a tray for 2, and 6 files
        try:
            office.submit(lambda n=number: file(n))
        except Full as error:
            log.append(f"{number} refused")
        if number <= 2:
            all_in.acquire()                                # wait until the clerk has it on the desk
    before = len(log)
    gate.set()
    office.close()
    print(f"{when_full:12} at the door: {', '.join(log[:before]) or 'nothing':38} done by clerks: {', '.join(sorted(log[before:]))}")


if __name__ == "__main__":
    for answer in Office.ANSWERS:
        day(answer)
