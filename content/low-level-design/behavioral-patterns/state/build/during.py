# during.py: an event arrives while the action of the previous one is still running. Three orders, two evenings.
from collections import deque
from step3 import Cards

class Phone:
    """Carries the actions out. `answers` says which event an action brings back at once: {"show": "close"}."""
    def __init__(self, order, answers):
        self.machine, self.order, self.answers = Cards(), order, dict(answers)
        self.picture, self.line, self.waiting, self.busy, self.log = False, False, deque(), False, []

    def do(self, action):
        for part in filter(None, action.split(", ")):
            self.log.append(part if self.line or part != "say bye" else "say bye (no line!)")
            if part == "dial": self.line = True
            if part in ("show", "hide"): self.picture = part == "show"
            if part in self.answers:
                self.event(self.answers.pop(part))

    def step(self, event):
        if event == "lost":
            self.line = False
        old = self.machine.top
        action = self.machine.handle(event)
        if self.order == "action first":
            new, self.machine.top = self.machine.top, old        # the old card stays on top ...
            self.do(action)
            self.machine.top = new                               # ... until the action is done
        else:
            self.do(action)

    def event(self, event):
        if self.order != "queue":
            return self.step(event)
        self.waiting.append(event)
        if not self.busy:
            self.busy = True
            try:
                while self.waiting:
                    self.step(self.waiting.popleft())
            finally:
                self.busy = False

if __name__ == "__main__":
    for title, events, answers in (("close arrives during 'show'", ["open", "ready"], {"show": "close"}),
                                   ("lost arrives during 'hide'", ["open", "ready", "close"], {"hide": "lost"})):
        print(title)
        for order in ("action first", "state first", "queue"):
            phone = Phone(order, answers)
            for event in events:
                phone.event(event)
            print(f"  {order:13} {phone.machine.state:8} picture {'on ' if phone.picture else 'off'}  {' | '.join(phone.log)}")
