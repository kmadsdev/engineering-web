# Step 2: every company gets a way back, and the plan is walked backward from where it stopped.
import step1

class Company(step1.Company):
    def undo(self, trip):
        self.book[trip] = "undone"          # a new entry over the old one. The row doesn't vanish
        return "undone"

def saga(trip, plan):
    stopped = step1.forward(trip, plan)
    if stopped:
        for company in reversed(plan[:plan.index(stopped)]):
            print(f"  {company.name:7} {company.undo(trip)}")
    return "undone" if stopped else "finished"

if __name__ == "__main__":
    for trip, full in (310, False), (311, True):
        plan = [Company("hotel"), Company("card"), Company("flight", full), Company("email")]
        print("trip", trip)
        print("  trip", saga(trip, plan))
        step1.show(plan)
