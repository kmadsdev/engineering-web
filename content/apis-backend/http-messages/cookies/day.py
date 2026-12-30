# Sami's day: which of the three cookies travel, and when. Run: python3 day.py
# 40 ms each way between browser and dashboard. The rules are those of build/step4.py.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "build"))
from step4 import REQUESTS, filled  # noqa: E402

DAY = [("11:00:00.000", 0), ("12:00:00.000", 1), ("13:00:00.081", 3), ("13:00:00.082", 2)]   # time of leaving, request


def later(clock, ms):
    head, tail = clock.rsplit(".", 1)
    return f"{head}.{int(tail) + ms:03d}"


def rows():
    jar = filled()
    for clock, n in DAY:
        what, method, path, request = REQUESTS[n]
        sent = jar.header("https://dash.orchard.example" + path, **request)
        names = [part.split("=")[0] for part in sent.split("; ")]
        yield clock, later(clock, 40), f"{method} {path}", what, names


if __name__ == "__main__":
    print("leaves        arrives       request         cookies that travel")
    for left, there, request, what, names in rows():
        print(f"{left}  {there}  {request:15s} {', '.join(names):18s} {what}")
