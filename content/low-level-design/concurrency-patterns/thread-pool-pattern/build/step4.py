# Step 4: a ticket for every file, so that no error gets lost. Run: python3 step4.py
import threading
from step3 import Full, Office


class Ticket:
    def __init__(self):
        self.settled, self.value, self.error = threading.Event(), None, None

    def settle(self, value=None, error=None):
        self.value, self.error = value, error
        self.settled.set()

    def wait(self, limit=None):
        if not self.settled.wait(limit):
            raise TimeoutError(f"nothing after {limit} s")
        if self.error is not None:
            raise self.error
        return self.value


class TicketOffice(Office):
    def ask(self, work, *args):
        ticket = Ticket()

        def job():
            try:
                ticket.settle(work(*args))
            except BaseException as error:
                ticket.settle(error=error)      # not printed, not swallowed: it waits for whoever asks

        job.dropped = lambda: ticket.settle(error=Full("thrown out of the tray"))
        ticket.job = job                        # exercise 3 uses this
        self.submit(job)
        return ticket


if __name__ == "__main__":
    office = TicketOffice(clerks=2, limit=10)
    good, bad = office.ask(divmod, 50, 8), office.ask(divmod, 50, 0)
    print("good:", good.wait())
    try:
        bad.wait()
    except ZeroDivisionError as error:
        print("bad: ", type(error).__name__)
    office.close()
