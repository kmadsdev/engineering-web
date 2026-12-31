# Break it: a file is thrown out of the tray, and its ticket isn't told. Run: python3 drop.py
import threading
from step3 import Full
from step4 import TicketOffice


class Silent(TicketOffice):
    def submit(self, job):
        del job.dropped                         # the line of step 4, taken away again
        super().submit(job)


for kind in Silent, TicketOffice:
    office = kind(1, limit=1, when_full="drop_old")
    begun, gate = threading.Event(), threading.Event()
    office.ask(lambda: (begun.set(), gate.wait(5)))
    begun.wait(5)                               # the only clerk is busy
    old = office.ask(lambda: "old")             # waits in the tray ...
    office.ask(lambda: "new")                   # ... and is thrown out by this one
    gate.set()
    office.close()
    try:
        old.wait(0.5)
    except (TimeoutError, Full) as error:
        print(f"{kind.__name__}: the owner of the old file hears: {error}")
