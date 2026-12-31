# Answer 3: a clerk who waits for the own office takes that slip out of the tray and does it. Run: python3 ex3.py
import threading
from step4 import TicketOffice


class HelpfulOffice(TicketOffice):
    def wait_for(self, ticket):
        if threading.current_thread() in self.clerks:
            with self.news:
                mine = ticket.job in self.tray
                if mine:
                    self.tray.remove(ticket.job)
            if mine:                            # nobody had begun it, so I do it myself
                ticket.job()
        return ticket.wait()                    # done already, or in somebody's hands


def count(office, depth):
    """A file that needs two others, which need two others ... Returns how many files there were."""
    if depth == 0:
        return 1
    calls = [office.ask(count, office, depth - 1) for _ in range(2)]
    return 1 + sum(office.wait_for(call) for call in calls)


if __name__ == "__main__":
    for clerks in 1, 2, 3, 8:
        for _ in range(50):
            office = HelpfulOffice(clerks, limit=1000)
            assert office.ask(count, office, 5).wait(10) == 2 ** 6 - 1
            office.close()
        print(f"clerks: {clerks}, 50 rounds of 63 files that wait for each other, all done")
    office = HelpfulOffice(1, limit=10_000)
    many = [office.ask(count, office, 1) for _ in range(3000)]
    print("clerks: 1, 3,000 files with two calls each:", sum(ticket.wait(20) for ticket in many), "done")
    office.close()
