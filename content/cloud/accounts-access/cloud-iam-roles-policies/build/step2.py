# New: a "never" beats every "yes", and * stands for any text
from fnmatch import fnmatchcase as like            # like("medicine/morphine", "medicine/*") is True

def matches(sheet, request):                       # a field that the sheet doesn't have fits everything
    return all(like(request[k], sheet.get(k, "*")) for k in ("Principal", "Action", "Resource"))

def find(effect, request, sheets, matches=matches):
    return next((s["Sid"] for s in sheets if s["Effect"] == effect and matches(s, request)), None)

def decide(request, sheets, matches=matches):
    never = find("Deny", request, sheets, matches)
    if never: return "no, never: " + never
    yes = find("Allow", request, sheets, matches)
    return "yes, " + yes if yes else "no, nobody said yes"

SHEETS = [
    {"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
    {"Sid": "NoTrials",    "Effect": "Deny",  "Action": "*", "Resource": "medicine/trial-*"},
]

if __name__ == "__main__":
    for what in ("medicine/morphine", "medicine/trial-7", "files/room-12"):
        request = {"Principal": "ward-nurse", "Action": "fetch", "Resource": what}
        print(f"{what:18}->", decide(request, SHEETS), "| pile turned over:", decide(request, SHEETS[::-1]))
