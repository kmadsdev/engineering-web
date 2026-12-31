# Step 5: a clerk who calls the own office. Run: python3 step5.py CLERKS FILES [guard]
import sys
import threading
from step4 import Ticket, TicketOffice


class GuardedTicket(Ticket):
    office = None

    def wait(self, limit=None):
        if threading.current_thread() in self.office.clerks and not self.settled.is_set():
            raise RuntimeError("a clerk would wait for the own office")
        return super().wait(limit)


def morning(clerks, files, guard=False):
    office, gate = TicketOffice(clerks, limit=100), threading.Barrier(files)

    def question():
        gate.wait(5)                                    # the bad moment: all have begun before anybody calls
        call = office.ask(lambda: "stamp")
        if guard:
            call.__class__, call.office = GuardedTicket, office
        return call.wait()

    tickets = [office.ask(question) for _ in range(files)]
    try:
        answers = [ticket.wait(2) for ticket in tickets]
        return f"{len(answers)} files done"
    except TimeoutError:
        done = sum(ticket.settled.is_set() for ticket in tickets)
        return f"STUCK: {office.busy} clerks at work, {len(office.tray)} calls in the tray, {done} files done"
    except RuntimeError as error:
        return f"refused: {error}"


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) not in (2, 3) or not all(w in map(str, range(1, 51)) for w in words[:2]) or words[2:] not in ([], ["guard"]) or int(words[0]) < int(words[1]):
        sys.exit("usage: python3 step5.py CLERKS FILES [guard], with 1 to 50 clerks and at most as many files")
    print(f"{words[0]} clerks, {words[1]} files with a question: {morning(int(words[0]), int(words[1]), len(words) == 3)}")
