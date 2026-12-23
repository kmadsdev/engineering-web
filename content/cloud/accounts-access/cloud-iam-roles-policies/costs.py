# The computed numbers of the page: what revoking costs, how long a session should live, how full a policy gets.
# Run: python3 costs.py [revoke | session | size]
import json, sys
part = sys.argv[1] if len(sys.argv) > 1 else "all"
HOUR = 17123                                              # revenue of an average hour, dollars
at = lambda h, m: h * 60 + m
if part in ("all", "revoke"):
    cut, renewed = at(9, 41), at(14, 40) - 5              # new keys come at least 5 minutes before 14:40
    wait, replace = (renewed - cut) / 60 * HOUR, 8 / 60 * HOUR
    assert (at(14, 40) - at(9, 12), cut - at(9, 12), renewed - cut) == (328, 29, 294)
    assert round(wait) == 83903 and round(replace) == 2283
    print("minutes after 09:41   wait for new keys   replace 12 machines   refuse one session")
    for m in (0, 4, 8, 60, 120, 180, 240, 294): print(f"{m:10}{min(m, 294) / 60 * HOUR:20,.0f}{min(m, 8) / 60 * HOUR:20,.0f}{0:20}")
if part in ("all", "session"):
    OUT = 88                                              # minutes without STS, October 20, 2025
    late = lambda m: min(1, OUT / m)                      # keys renewed at the end: what is left is spread over 0 .. m
    early = lambda m: min(1, max(0, OUT - m / 2) / (m / 2))   # renewed at half time: over m/2 .. m
    assert round(late(360) * 100) == 24 and early(180) == early(176) == 0 and early(120) == 28 / 60
    print("session   programs that stop in 88 min without STS     a stolen key still lives, on average")
    print("          renewed at the end   renewed at half time     renewed at the end   at half time")
    for m in (15, 60, 120, 176, 180, 360, 720):
        print(f"{m / 60:5.2f} h{late(m) * 100:14.0f} %{early(m) * 100:21.0f} %{m / 2 / 60:22.2f} h{m * .75 / 60:15.2f} h")
if part in ("all", "size"):
    def policy(n):
        names = [f"arn:aws:s3:::marola-prod-{i:03}-documents" for i in range(1, n + 1)]
        return len(json.dumps({"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Action": ["s3:GetObject", "s3:ListBucket"],
                               "Resource": [r for a in names for r in (a, a + "/*")]}]}, separators=(",", ":")))
    fits = max(n for n in range(1, 200) if policy(n) <= 6144)
    print("buckets by name   characters of 6,144")
    for n in (1, 2, fits, fits + 1): print(f"{n:8}{policy(n):17,}")
if part == "all":
    print(f"role assumptions: {40000 / 3600:.1f}/s at 1 h, {40000 / 900:.1f}/s at 15 min, {40000 / 900 / 600 * 100:.1f} % of 600/s, all at once {40000 / 60 / 600:.1f} s in 60 accounts, {40000 / 600:.0f} s in one")
    print(f"unused: 2 % of 51,000 = {51000 * .02:,.0f} used, {51000 * .98:,.0f} not; a yearly job in 90 days: {90 / 365 * 100:.0f} %")
