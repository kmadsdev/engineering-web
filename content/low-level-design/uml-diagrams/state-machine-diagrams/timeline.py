# Order 5018 in slow motion. The times are set: 1 ms per statement, 398 ms for the bank.
# Run: python3 timeline.py look | where | late
import sys

row = {"state": "packed"}
def say(ms, who, what): print(f"{ms:5} ms  {who:8} {what:52} row: {row['state']}")
def move(after):                                         # UPDATE ... WHERE id = 5018 AND state = 'packed'
    if row["state"] != "packed": return 0
    row["state"] = after; return 1

def look():
    website = row["state"]; say(0, "website", f"looks: {website}. Canceling is fine")
    say(1, "website", "asks the bank to send 12.00 back")
    counter = row["state"]; say(100, "counter", f"looks: {counter}. Handing over is fine")
    if counter == "packed": row["state"] = "shipped"; say(101, "counter", "writes shipped. The courier takes the parcel")
    say(399, "bank", "done, 12.00 is on its way to Maelle")
    if website == "packed": row["state"] = "canceled"; say(400, "website", "writes canceled over it")

def where():
    n = move("canceled"); say(0, "website", f"UPDATE ... WHERE state = 'packed': {n} row")
    assert n == 1; say(1, "website", "asks the bank to send 12.00 back")
    n = move("shipped"); say(100, "counter", f"UPDATE ... WHERE state = 'packed': {n} rows. Stop!")
    assert n == 0; say(399, "bank", "done, 12.00 is on its way to Maelle")

def late():
    n = move("shipped"); say(0, "counter", f"UPDATE ... WHERE state = 'packed': {n} row")
    n = move("canceled"); say(3000, "website", f"UPDATE ... WHERE state = 'packed': {n} rows. Too late")
    assert n == 0

todo = {"look": look, "where": where, "late": late}.get(sys.argv[1] if len(sys.argv) > 1 else "")
if not todo: sys.exit("say look, where or late")
todo()
