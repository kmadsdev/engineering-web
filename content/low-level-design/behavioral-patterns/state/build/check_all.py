# check_all.py: one test for all four. First the 30 squares, then every row of up to 5 events.
import itertools, tempfile
from step1 import EVENTS, Letter
from step2 import TABLE, Fridge
from step3 import Cards
import java

WAY = {"OFF": "", "OPENING": "open", "OPEN": "open ready", "CLOSING": "open ready close", "WAITING": "open lost"}
# typed by hand from the drawing, never copied from one of the programs
EXPECTED = {
    "OFF":     ["OPENING dial", "OFF ", "OFF ", "OFF ", "OFF ", "OFF "],
    "OPENING": ["OPENING ", "OPEN show", "CLOSING say bye", "WAITING wait 1 s", "OFF show busy", "WAITING wait 1 s"],
    "OPEN":    ["OPEN ", "OPEN ", "CLOSING hide, say bye", "WAITING hide, wait 1 s", "OFF hide", "OPEN "],
    "CLOSING": ["CLOSING ", "CLOSING ", "CLOSING ", "OFF ", "OFF ", "OFF "],
    "WAITING": ["OPENING dial", "WAITING ", "OFF stop", "WAITING ", "WAITING ", "OPENING dial"]}
SQUARES = [(state, event) for state in WAY for event in EVENTS]
ROWS = [" ".join(row) for n in range(1, 6) for row in itertools.product(EVENTS, repeat=n)]

def answers(new_machine, rows):
    """What a machine does with each row of events: "STATE action;STATE action;..." """
    result = []
    for row in rows:
        machine, text = new_machine(), ""
        for event in row.split():
            action = machine.handle(event)
            text += f"{machine.state} {action};"
        result.append(text)
    return result

def last(text):
    return text.split(";")[-2]

def wrong_squares(run):
    """run: a function from rows to answers"""
    got = run([f"{WAY[state]} {event}".strip() for state, event in SQUARES])
    return [(state, event, last(text)) for (state, event), text in zip(SQUARES, got)
            if last(text) != EXPECTED[state][EVENTS.index(event)]]

def main():
    with tempfile.TemporaryDirectory() as folder:
        problem = java.compile_java(java.source(), folder)
        assert not problem, problem
        runs = {"letter": lambda rows: answers(Letter, rows), "table": lambda rows: answers(lambda: Fridge(TABLE), rows),
                "cards": lambda rows: answers(Cards, rows), "types": lambda rows: java.run_java(folder, rows)}
        assert len(SQUARES) == 30 and len(ROWS) == 6 + 36 + 216 + 1296 + 7776
        reference = runs["letter"](ROWS)
        for name, run in runs.items():
            same = sum(a == b for a, b in zip(run(ROWS), reference))
            print(f"{name:7} {30 - len(wrong_squares(run))} of 30 squares right, {same:,} of {len(ROWS):,} rows as in the letter")

if __name__ == "__main__":
    main()
