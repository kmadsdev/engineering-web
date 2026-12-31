# quiet_match.py: a match with assert_never and one forgotten state. Needs Python 3.11 or later.
from typing import Literal, assert_never

State = Literal["OFF", "OPENING", "OPEN", "CLOSING", "WAITING"]

def close(state: State):
    match state:
        case "OFF":     return "OFF", ""
        case "OPEN":    return "CLOSING", "hide, say bye"
        case "CLOSING": return "CLOSING", ""
        case "WAITING": return "OFF", "stop"
        case _:         assert_never(state)

for state in ("OPEN", "WAITING", "OPENING"):
    try:
        print(f"{state:8} {close(state)}")
    except AssertionError as error:
        print(f"{state:8} {error}")
