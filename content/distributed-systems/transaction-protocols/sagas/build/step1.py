# Step 1: four companies and one plan. Nobody has thought about the way back.
class Company:
    def __init__(self, name, says_no=False):
        self.name, self.says_no, self.book = name, says_no, {}

    def do(self, trip):
        if self.says_no:
            return "no"
        self.book[trip] = "done"
        return "yes"

def forward(trip, plan):
    for company in plan:
        answer = company.do(trip)
        print(f"  {company.name:7} {answer}")
        if answer == "no":
            return company

def show(plan):
    print("  left:", ", ".join(f"{c.name} {t} {s}" for c in plan for t, s in c.book.items()))

if __name__ == "__main__":
    plan = [Company("hotel"), Company("card"), Company("flight", says_no=True), Company("email")]
    print("trip 311")
    forward(311, plan)
    show(plan)
