# The pool of step 3 against a plain list, for every small setting. Run: python3 check.py [mistake]
import contextlib
import io
import sys
import threading
import time
from step3 import Full, Office


def plain(clerks, limit, files):
    """What should happen, without any thread: files in hand, files in the tray, files refused, order of starts."""
    hand, tray, refused = [], [], []
    for file in range(1, files + 1):
        (hand if len(hand) < clerks else tray if len(tray) < limit else refused).append(file)
    first, waiting, starts = list(hand), list(tray), []
    while hand:
        hand.remove(min(hand))                  # the clerk with the lowest number is finished first ...
        if tray:
            starts.append(tray[0])              # ... and takes the file that has waited longest
            hand.append(tray.pop(0))
    return first, waiting, refused, starts


def real(clerks, limit, files, office_class):
    office, begun, log = office_class(clerks, limit), threading.Semaphore(0), []
    gates, refused = {f: threading.Event() for f in range(1, files + 1)}, []

    def work(file):
        log.append(file)
        begun.release()
        gates[file].wait(2)

    def next_start():
        if not begun.acquire(timeout=2):
            raise SystemExit(f"nobody took a file: {clerks} clerks, limit {limit}, {files} files")

    for file in range(1, files + 1):
        try:
            office.submit(lambda f=file: work(f))
        except Full:
            refused.append(file)
        else:
            if file <= clerks:
                next_start()
    first, waiting = list(log), files - len(log) - len(refused)
    hand = list(log)
    for _ in range(files - len(refused)):
        file = min(hand)
        hand.remove(file)
        gates[file].set()
        if len(log) < files - len(refused):
            next_start()
            hand.append(log[-1])
    office.close()
    return first, log[len(first):], refused, log[len(first):], waiting


def evening(clerks, office_class):
    """Every clerk gets a bad file. Then come good ones, and the office closes while three lie in the tray. How many are done?"""
    office, begun, done = office_class(clerks, 3), threading.Semaphore(0), []

    def last_files():
        begun.release()
        end = time.monotonic() + 2
        while office.open and time.monotonic() < end:
            time.sleep(0.001)                   # in hand until the office is closed
        done.append(1)

    with contextlib.redirect_stderr(io.StringIO()):
        for _ in range(clerks):
            office.submit(lambda: 1 / 0)
        end = time.monotonic() + 2
        while (office.tray or office.busy) and time.monotonic() < end:
            time.sleep(0.001)
        try:
            for file in range(clerks + 3):
                office.submit(last_files)
                if file < clerks:
                    begun.acquire(timeout=2)    # wait until a clerk has it in hand
        except Full:
            return "a clerk is missing after a bad file"
        office.close()
    return f"{len(done)} of {clerks + 3} files done"


class ForgetsFreeClerks(Office):
    """The mistake that is easy to make: only the tray is counted, not the clerk who has nothing to do."""
    def submit(self, job):
        with self.news:
            if len(self.tray) >= self.limit:
                raise Full()
            self.tray.append(job)
            self.news.notify()


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["mistake"]):
        sys.exit("usage: python3 check.py [mistake]")
    office_class = ForgetsFreeClerks if sys.argv[1:] else Office
    tried = wrong = 0
    example = None
    for clerks in 1, 2, 3:
        for limit in 0, 1, 2, 3:
            for files in range(1, 7):
                tried += 1
                want, got = plain(clerks, limit, files), real(clerks, limit, files, office_class)
                if want != got[:4] or got[4] != len(want[1]):
                    wrong += 1
                    example = example or f"{clerks} clerk, limit {limit}, {files} file: should refuse {want[2]}, refused {got[2]}"
    print(f"{tried} settings tried, {wrong} differ from the plain list")
    if example:
        print("first:", example)
    elif office_class is Office:
        print("closing time after a bad file, with 1, 2 and 3 clerks:", ", ".join(evening(clerks, Office) for clerks in (1, 2, 3)))
