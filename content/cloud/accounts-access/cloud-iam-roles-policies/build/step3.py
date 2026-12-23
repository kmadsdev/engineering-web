# New: conditions about facts of the request, and what happens when a fact is missing
import step2
from fnmatch import fnmatchcase as like

TESTS = {
    "StringLike":    lambda have, want: have is not None and like(have, want),
    "StringNotLike": lambda have, want: have is None or not like(have, want),       # missing fact: true
    "DateLessThan":  lambda have, want: have is not None and have < want,
    "Null":          lambda have, want: (have is None) == (want == "true"),
}

def matches(sheet, request):
    if not step2.matches(sheet, request): return False
    for test, pairs in sheet.get("Condition", {}).items():      # every condition must hold
        holds = TESTS[test]
        if not all(holds(request["facts"].get(key), want) for key, want in pairs.items()): return False
    return True

def decide(request, sheets):
    return step2.decide(request, sheets, matches)

SHEETS = [
    {"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
    {"Sid": "OnlyTheFrontDoor", "Effect": "Deny", "Condition": {"StringNotLike": {"door": "front"}}},
]

if __name__ == "__main__":
    for facts in ({"door": "front"}, {"door": "yard window"}, {}):
        request = {"Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/morphine", "facts": facts}
        print(f"{str(facts):25}->", decide(request, SHEETS))
