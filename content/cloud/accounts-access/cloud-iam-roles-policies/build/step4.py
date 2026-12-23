# New: the policies lie in two houses. From here on with the names of the ticket shop
from step2 import find
from step3 import matches

PROD, VENUES = "111122223333", "444455556666"                  # account numbers: Linden Clinic, Harbor Hospital
CHECKOUT = PROD + ":role/checkout"
POLICIES = {
    "resource": [{"Sid": "CheckoutReads", "Effect": "Allow", "Principal": CHECKOUT, "Action": "s3:GetObject", "Resource": "seatmaps/*"},
                 {"Sid": "OnlyOurEndpoint", "Effect": "Deny", "Action": "s3:*", "Condition": {"StringNotLike": {"aws:SourceVpce": "vpce-0a17*"}}}],
    "identity": [{"Sid": "ReadSeatmaps", "Effect": "Allow", "Action": "s3:GetObject", "Resource": "seatmaps/*"}],
    "boundary": [{"Sid": "AppCeiling", "Effect": "Allow", "Action": "s3:Get*"}, {"Sid": "AppCeiling", "Effect": "Allow", "Action": "sts:AssumeRole"}],
}

def decide(request, policies):
    says = lambda effect, kind: find(effect, request, policies.get(kind) or [], matches)
    for kind in policies:                                       # 1. one "never" anywhere ends it
        if says("Deny", kind): return f"no, never: {says('Deny', kind)} ({kind})"
    gives = [says("Allow", "resource"), says("Allow", "identity")]
    across = request["Principal"].split(":")[0] != request["owner"]
    strict = request["Action"].startswith(("kms:", "sts:AssumeRole"))      # keys and roles: their own list must say yes
    if across: enough = all(gives)                              # 2. two houses: both must say yes
    elif strict: enough = gives[0]                              #    a key or a role: its own list must
    else: enough = any(gives)                                   #    one house: one yes is enough
    if not enough:
        return "no, no yes from: " + " or ".join(k for k, g in zip(("resource", "identity"), gives) if not g)
    for ceiling in ("scp", "rcp", "boundary", "session"):       # 3. every ceiling that exists must contain it
        if ceiling in policies and not says("Allow", ceiling): return "no, above the ceiling: " + ceiling
    return "yes, " + " + ".join(g for g in gives if g)

def request(do="s3:GetObject", what="seatmaps/venue-17.json", who=CHECKOUT, owner=VENUES, **facts):
    facts = {"aws:SourceVpce": "vpce-0a17c3", "aws:TokenIssueTime": None, **{k.replace("_", ":"): v for k, v in facts.items()}}
    return {"Principal": who, "Action": do, "Resource": what, "owner": owner, "facts": facts}

if __name__ == "__main__":
    print("checkout reads a seat map     ", decide(request(), POLICIES))
    print("the same from a laptop        ", decide(request(aws_SourceVpce=None), POLICIES))
    print("Linden's sheet is missing     ", decide(request(), {**POLICIES, "identity": []}))
    print("Harbor's list is missing      ", decide(request(), {**POLICIES, "resource": []}))
    wide = {**POLICIES, "resource": POLICIES["resource"][1:] + [{"Sid": "All", "Effect": "Allow"}], "identity": [{"Sid": "All", "Effect": "Allow"}]}
    print("both say yes to a deletion    ", decide(request("s3:DeleteObject"), wide))
    print("no list, but in the same house", decide(request(owner=PROD), {**POLICIES, "resource": []}))
