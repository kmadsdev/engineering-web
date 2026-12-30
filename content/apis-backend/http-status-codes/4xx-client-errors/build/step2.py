# Step 2: a client that knows five things to do. Run: python3 step2.py
import time
from email.utils import parsedate_to_datetime
from step1 import ORDER, PEOPLE, SHEETS, ask, start

def what_next(status):                                     # the whole art: from a number to an action
    if status in (408, 421, 425, 429): return "wait"         # 421: a new connection helps, and ask() always opens one
    if status == 401: return "log in"
    if status in (409, 412, 428): return "reload"
    if status in (403, 404, 410, 451): return "give up"
    return "fix"                                           # 400, 422, and every 4xx we've never heard of

def pause(text):                                           # Retry-After is a number of seconds, or a date
    try: return float(text)
    except ValueError: return max(0, parsedate_to_datetime(text).timestamp() - time.time())

def change_date(port, order, key, seen, body, saw_date="2027-02-26"):
    done = []                                              # each cure is tried once, then a person has to look
    while True:
        status, headers, answer = ask(port, "PATCH", order, key, seen, body)
        if status < 400: return done + [f"{status} saved"]
        step = what_next(status)
        if step in ("fix", "give up") or f"{status} {step}" in done: return done + [f"{status} {step}, tell a person"]
        done.append(f"{status} {step}")
        if step == "wait": time.sleep(pause(headers.get("Retry-After", "1")))
        if step == "log in": key = "key_duarte"            # stands for: fetch a new token
        if step == "reload":
            status, headers, sheet = ask(port, "GET", order, key)
            if status != 200: return done + [f"{status} on the reload, tell a person"]
            if sheet["state"] != "waiting": return done + [f"it's {sheet['state']}, tell a person"]
            if sheet["date"] != saw_date: return done + [f"somebody chose {sheet['date']}, tell a person"]
            seen = headers["ETag"]

if __name__ == "__main__":
    port = start()
    for name, *call in PEOPLE:
        SHEETS[ORDER].update(version=8, date="2027-02-26")   # everybody finds the same sheet
        print(f"{name:12} " + " -> ".join(change_date(port, *call)))
    for turn in range(3): ask(port, "GET", ORDER, "key_timo")
    SHEETS[ORDER].update(version=8, date="2027-02-26")
    print(f"{'Timo':12} " + " -> ".join(change_date(port, ORDER, "key_timo", '"8"', '{"date":"2027-02-27"}')))
