# numbered.py: answer to exercise 3. News carries the number of its call, a timer the number of the state change that set it.
from step3 import Cards

class Numbered:
    def __init__(self):
        self.machine, self.call, self.change = Cards(), 0, 0

    def handle(self, event, number=None):
        """A tap has no number: it's always about now."""
        if number is not None and number != (self.change if event == "timer" else self.call):
            return "(old news)"
        before = self.machine.top
        action = self.machine.handle(event)
        self.call += "dial" in action
        self.change += self.machine.top is not before
        return action

EVENINGS = {"lost belongs to the first call": [("open", None), ("timer", 1), ("timer", 2), ("lost", 1), ("ready", 2)],
            "the timer of OPENING rings in CLOSING": [("open", None), ("close", None), ("timer", 1), ("bye", 1)]}

if __name__ == "__main__":
    for title, evening in EVENINGS.items():
        plain, phone = Cards(), Numbered()
        print(title)
        for event, number in evening:
            plain.handle(event)
            action = phone.handle(event, number)
            print(f"  {event:5} {number or '-'}   without numbers {plain.state:8} with numbers {phone.machine.state:8} {action}".rstrip())
