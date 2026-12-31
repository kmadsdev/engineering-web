# slow.py: close arrives while the connection is still opening. The same evening with a letter that has a hole, and with cards.
import heapq, pathlib
from hole import cut, load
from step3 import Cards

ONE_WAY = 300                 # ms from the phone to the monitor
RATE, HOURS = 1_000_000, 3    # bit/s of the picture, length of the evening

def evening(machine):
    todo = [(0, 1, "phone", "open"), (400, 2, "phone", "close")]
    number = 2
    lines = []
    while todo:
        t, _, where, what = heapq.heappop(todo)
        if where == "monitor":                                 # it answers every message at once
            number += 1
            heapq.heappush(todo, (t + ONE_WAY, number, "phone", {"dial": "ready", "say bye": "bye"}[what]))
            lines.append(f"{t:5} ms  monitor gets '{what}'")
            continue
        before, action = machine.state, machine.handle(what)
        lines.append(f"{t:5} ms  phone: {what:6} {before:8} -> {machine.state:8} {action}".rstrip())
        for part in action.split(", "):
            if part in ("dial", "say bye"):
                number += 1
                heapq.heappush(todo, (t + ONE_WAY, number, "monitor", part))
    return lines, machine.state

if __name__ == "__main__":
    text = (pathlib.Path(__file__).resolve().parent / "step1.py").read_text()
    letter = load(cut(text, '''            if self.state == "OPENING":
                self.state = "CLOSING"
                return "say bye"
            elif self.state == "OPEN":
                self.state = "CLOSING"''', '''            if self.state == "OPEN":
                self.state = "CLOSING"''')).Letter()
    for title, machine in (("the letter with a hole", letter), ("the cards", Cards())):
        lines, state = evening(machine)
        print(title, *lines, sep="\n")
        sent = RATE / 8 * HOURS * 3600 if state == "OPEN" else 0
        print(f"  after {HOURS} hours: {state}, {sent / 1e9:.2f} GB")
