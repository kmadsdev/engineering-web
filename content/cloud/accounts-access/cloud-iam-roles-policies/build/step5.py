# New: roles that are borrowed for a time, and the morning on which a session is stolen
from step4 import CHECKOUT, PROD, POLICIES, decide, request

REPORT = PROD + ":role/report"
ROLES = {CHECKOUT: POLICIES["identity"] + [{"Sid": "MayBorrowReport", "Effect": "Allow", "Action": "sts:AssumeRole"}],
         REPORT: [{"Sid": "ReadAllOfProd", "Effect": "Allow", "Action": "s3:GetObject", "Resource": "receipts/*"}]}
TRUST = {REPORT: [{"Sid": "TrustsCheckout", "Effect": "Allow", "Principal": CHECKOUT, "Action": "sts:AssumeRole"}]}

def clock(text): return int(text[:2]) * 60 + int(text[3:5])    # "09:20" is minute 560
def hhmm(minute): return f"{minute // 60:02}:{minute % 60:02}"

def lend(role, now, minutes): return {"role": role, "issued": now, "ends": hhmm(clock(now) + minutes)}

def call(session, now, do="s3:GetObject", what="seatmaps/venue-17.json", lists=None, **facts):
    if now >= session["ends"]: return "no, the session ended at " + session["ends"]
    ask = request(do, what, session["role"], aws_TokenIssueTime=session["issued"], **facts)
    if lists is not None: ask["owner"] = PROD                  # receipts and roles lie at home, in mar-prod
    resource = POLICIES["resource"] if lists is None else lists
    return decide(ask, {"resource": resource, "identity": ROLES[session["role"]]})

def assume(session, role, now):                                 # a role that borrows a role gets 1 h at most
    answer = call(session, now, "sts:AssumeRole", role, TRUST[role])
    return lend(role, now, 60) if answer.startswith("yes") else answer

def revoke(role, before):
    ROLES[role] = ROLES[role] + [{"Sid": "AWSRevokeOlderSessions", "Effect": "Deny",
                                  "Condition": {"DateLessThan": {"aws:TokenIssueTime": before}}}]

if __name__ == "__main__":
    say = lambda now, what, answer: print(f"{now}  {what:46}{answer}")
    keys = lend(CHECKOUT, "08:40", 360)
    say("08:40", "i-0c4e gets keys for checkout", "until " + keys["ends"])
    say("09:12", "thief, laptop: read a seat map", call(keys, "09:12", aws_SourceVpce=None))
    chained = assume(keys, REPORT, "09:20")
    say("09:20", "thief: borrow the role report", "until " + chained["ends"])
    say("09:21", "thief, as report: read a receipt", call(chained, "09:21", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
    revoke(CHECKOUT, "09:41:30")
    say("09:41", "Marola revokes checkout, cut-off 09:41:30", "")
    say("09:42", "thief: borrow report once more", assume(keys, REPORT, "09:42"))
    say("09:42", "honest i-0c4e: read a seat map", call(keys, "09:42"))
    say("09:42", "thief, as report: read a receipt", call(chained, "09:42", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
    say("09:49", "new instance, keys of 09:45: read a seat map", call(lend(CHECKOUT, "09:45", 360), "09:49"))
    say("10:20", "thief, as report: read a receipt", call(chained, "10:20", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
