# step1.py: the letter. First it asks what happened, then in which state we are.
import sys

EVENTS = ("open", "ready", "close", "lost", "bye", "timer")

class Letter:
    def __init__(self):
        self.state, self.failed = "OFF", 0

    def handle(self, event):
        if event == "open":
            if self.state == "OFF":
                self.state, self.failed = "OPENING", 0
                return "dial"
            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
        elif event == "ready":
            if self.state == "OPENING":
                self.state, self.failed = "OPEN", 0
                return "show"
        elif event == "close":
            if self.state == "OPENING":
                self.state = "CLOSING"
                return "say bye"
            elif self.state == "OPEN":
                self.state = "CLOSING"
                return "hide, say bye"
            elif self.state == "WAITING":
                self.state = "OFF"
                return "stop"
        elif event == "lost":
            if self.state == "OPENING":
                return self.wait()
            elif self.state == "OPEN":
                return "hide, " + self.wait()
            elif self.state == "CLOSING":
                self.state = "OFF"
        elif event == "bye":
            if self.state == "OPENING":
                self.state = "OFF"
                return "show busy"
            elif self.state == "OPEN":
                self.state = "OFF"
                return "hide"
            elif self.state == "CLOSING":
                self.state = "OFF"
        elif event == "timer":
            if self.state == "OPENING":
                return self.wait()
            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
            elif self.state == "CLOSING":
                self.state = "OFF"
        return ""

    def wait(self):
        self.state, self.failed = "WAITING", self.failed + 1
        return wait_text(self.failed)

def wait_text(failed):
    return f"wait {min(8, 2 ** (failed - 1))} s"        # 1, 2, 4, 8, 8, ...

def play(machine, events):
    wrong = [e for e in events if e not in EVENTS]
    if wrong:
        sys.exit(f"unknown event {wrong[0]!r}, I know: {' '.join(EVENTS)}")
    for event in events:
        action = machine.handle(event)
        print(f"{event:6} -> {machine.state:8} {action}")

if __name__ == "__main__":
    play(Letter(), sys.argv[1:] or ["open", "ready", "close", "bye"])
