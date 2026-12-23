# Decides 13 requests the way AWS documents it, and once more the way most people picture it. Run: python3 evaluate.py
# Layers per request: rcp, scp, res (resource policy), ident, bound, sess. None = no such policy exists.
from fnmatch import fnmatchcase as like

def cond(st, ctx):                                         # every operator must hold
    for op, key, want in st.get("if", []):
        have = ctx.get(key)
        if op == "Null": ok = (have is None) == want
        elif have is None: ok = "Not" in op or op.endswith("IfExists")      # the missing key
        elif op.startswith("StringNotLike"): ok = not like(have, want)
        elif op.startswith("StringLike"): ok = like(have, want)
        elif op == "DateLessThan": ok = have < want
        if not ok: return False
    return True

def hits(pol, effect, r):                                  # first matching statement, and whom it names
    for st in pol or []:
        who = st.get("who", "*")
        named = ("any" if who == "*" else "session" if who == r["role"] + "/" + r["name"] else
                 "role" if who == r["role"] else "account" if who == r["role"].split(":")[0] else None)
        if st["effect"] == effect and named and like(r["do"], st["do"]) and like(r["on"], st["on"]) \
           and cond(st, r["ctx"]): return st["sid"], named
    return None, None

def decide(r):
    p = r["pol"]
    for layer in ("rcp", "scp", "res", "ident", "bound", "sess"):           # 1. any explicit deny ends it
        sid, _ = hits(p.get(layer), "Deny", r)
        if sid: return "DENY ", f"{layer}: {sid}"
    allow = {k: hits(p.get(k), "Allow", r) for k in p}
    lacks = lambda k: p.get(k) is not None and not allow[k][0]
    for layer in ("rcp", "scp"):                                            # 2. both need an allow
        if lacks(layer): return "DENY ", f"{layer}: no allow"
    sid, named = allow.get("res", (None, None))
    same = r["role"].split(":")[0] == r["owner"]
    if not same and not sid: return "DENY ", "res: no allow, other account"
    if r["do"].startswith("kms:") and not sid: return "DENY ", "res: key policy has no allow"
    if same and named == "session": return "ALLOW", f"res: {sid} names the session"
    if not (same and named == "role") and not allow["ident"][0]: return "DENY ", "ident: no allow"
    for layer in ("bound", "sess"):
        if lacks(layer): return "DENY ", f"{layer}: no allow"
    return "ALLOW", f"ident: {allow['ident'][0]}" if allow["ident"][0] else f"res: {sid}"

def simple(r):                                             # deny wins, one allow is enough, no key = no match
    known = lambda st: all(k in r["ctx"] for op, k, _ in st.get("if", []) if op != "Null")
    pols = [[st for st in p or [] if known(st)] for p in r["pol"].values()]
    if any(hits(p, "Deny", r)[0] for p in pols): return "DENY "
    return "ALLOW" if any(hits(p, "Allow", r)[0] for k, p in zip(r["pol"], pols) if k in ("ident", "res")) else "DENY "

S = lambda sid, effect, do, on="*", who="*", **k: dict(sid=sid, effect=effect, do=do, on=on, who=who, **k)
FULL = [S("FullAWSAccess", "Allow", "*")]
VENUES, PROD, LAB, VENDOR = "444455556666", "111122223333", "222233334444", "777788889999"
CHECKOUT, SEAT, ORG = PROD + ":role/checkout", "marola-seatmaps/venue-17.json", {"org": "o-marola"}
RCP = FULL + [S("OnlyOurOrganization", "Deny", "s3:*", **{"if": [("StringNotLikeIfExists", "org", "o-marola")]})]
SEATS = [S("CheckoutReads", "Allow", "s3:GetObject", "marola-seatmaps/*", CHECKOUT),
         S("VendorReads", "Allow", "s3:GetObject", "marola-seatmaps/*", VENDOR),
         S("OnlyOurEndpoint", "Deny", "s3:*", who="*", **{"if": [("StringNotLike", "vpce", "vpce-0a17*")]})]
READ = [S("ReadSeatmaps", "Allow", "s3:GetObject", "marola-seatmaps/*"), S("Decrypt", "Allow", "kms:Decrypt")]
BOUND = [S("AppCeilingS3", "Allow", "s3:GetObject"), S("AppCeilingKms", "Allow", "kms:Decrypt"),
         S("AppCeilingSts", "Allow", "sts:AssumeRole")]
VIA = {"vpce": "vpce-0a17c3", **ORG}
CUT = [S("AWSRevokeOlderSessions", "Deny", "*", **{"if": [("DateLessThan", "issued", "09:41:30")]})]
def req(text, expect, do="s3:GetObject", on=SEAT, role=CHECKOUT, name="i-0c4e", owner=VENUES, ctx=VIA, **pol):
    base = dict(rcp=RCP, scp=FULL, res=SEATS, ident=READ, bound=BOUND)
    return dict(text=text, expect=expect, do=do, on=on, role=role, name=name, owner=owner, ctx=ctx, pol={**base, **pol})
DEL = dict(do="s3:DeleteObject", on="marola-receipts/7001.pdf", owner=PROD)
receipts = lambda who: [S("DeleteReceipt", "Allow", "s3:DeleteObject", "marola-receipts/*", who)]
KEY = dict(do="kms:Decrypt", on="key/seatmaps")
TESTS = [
    req("checkout reads a seat map in mar-venues", "ALLOW"),
    req("the same without the endpoint: no key vpce", "DENY ", ctx=ORG),
    req("role report, not named by the bucket", "DENY ", role=PROD + ":role/report"),
    req("vendor, named by the bucket policy", "DENY ", role=VENDOR + ":role/sync", ctx={"org": "o-vendor"}, scp=None, bound=None),
    req("delete a receipt, bucket names the ROLE", "DENY ", **DEL, res=receipts(CHECKOUT)),
    req("delete a receipt, bucket names the SESSION", "ALLOW", **DEL, res=receipts(CHECKOUT + "/i-0c4e")),
    req("account whose only SCP is a deny", "DENY ", role=LAB + ":role/checkout", owner=LAB, res=None, bound=None,
        scp=[S("DenyLeaveOrg", "Deny", "organizations:LeaveOrganization")]),
    req("session policy that allows only kms", "DENY ", sess=[S("OnlyKms", "Allow", "kms:*")]),
    req("decrypt, key policy names checkout", "ALLOW", **KEY, res=[S("KeyForCheckout", "Allow", "kms:Decrypt", who=CHECKOUT)]),
    req("decrypt in one account, empty key policy", "DENY ", **{**KEY, "owner": PROD}, res=[]),
    req("revoked: session issued 08:40:00", "DENY ", ctx={**VIA, "issued": "08:40:00"}, ident=READ + CUT),
    req("revoked: session issued 09:43:10", "ALLOW", ctx={**VIA, "issued": "09:43:10"}, ident=READ + CUT),
    req("revoked: access key of a user, no issue time", "ALLOW", ident=READ + CUT),
]
bad = naive = 0
print(f"{'request':48}{'expected':10}{'decided':9}{'simple':8}decided by")
for n, r in enumerate(TESTS, 1):
    got, why = decide(r); s = simple(r)
    bad += got != r["expect"]; naive += s != r["expect"]
    print(f"{n:2} {r['text']:45}{r['expect']:10}{got:9}{s + ('' if s == r['expect'] else '!'):8}{why}")
print(f"{len(TESTS)} requests: evaluator wrong {bad}, simple picture wrong {naive}")
raise SystemExit(bad > 0)
