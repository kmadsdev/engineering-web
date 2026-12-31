# Break it: the email goes out first, because it's the quickest step.
import step1
import step2

class Email(step2.Company):
    def undo(self, trip):                   # nobody can fetch a mail back. All that's left is a second one
        self.book[trip] = "'It's booked!', then 'Sorry, it isn't'"
        return "sorry"

order = "email", "hotel", "card", "flight"
plan = [(Email if name == "email" else step2.Company)(name, name == "flight") for name in order]
step2.saga(311, plan)
step1.show(plan)
