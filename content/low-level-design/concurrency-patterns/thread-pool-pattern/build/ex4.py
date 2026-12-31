# Answer 4: closing time with a limit. Run: python3 ex4.py
import threading
import time
from step3 import Full
from step4 import TicketOffice


class PunctualOffice(TicketOffice):
    def close(self, limit=None):
        """Finish for `limit` seconds. Then empty the tray, tell the tickets, and return how many clerks still work."""
        with self.news:
            self.open = False
            self.news.notify_all()
        end = None if limit is None else time.monotonic() + limit
        for clerk in self.clerks:
            clerk.join(None if end is None else max(0, end - time.monotonic()))
        with self.news:
            left = list(self.tray)
            self.tray.clear()
        for job in left:
            job.dropped()
        return sum(clerk.is_alive() for clerk in self.clerks)


if __name__ == "__main__":
    office, hung_up, begun = PunctualOffice(2, limit=10), threading.Event(), threading.Barrier(3)
    talks = [office.ask(lambda: (begun.wait(5), hung_up.wait(5))) for _ in range(2)]
    slips = [office.ask(print, "never printed") for _ in range(3)]
    begun.wait(5)
    print("clerks still at work after closing time:", office.close(limit=0.1))
    for slip in slips:
        try:
            slip.wait(1)
        except Full as error:
            print("slip:", error)
    hung_up.set()
    print("and once the calls are over:", office.close(limit=5))
