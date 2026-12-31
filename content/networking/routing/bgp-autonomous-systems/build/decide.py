# The order of decisions. Four offers for 203.0.113.0/24 at one router of Dunmore.
# Run: python3 decide.py, or python3 decide.py nomoney
import sys

#          name        pref  names          origin  med  outside  way inside  router
OFFERS = [("Fenn 1",    80, (64505, 64500),            0,  10, True,   0, "192.0.2.41"),
          ("Corrie 1", 200, (64502, 64501, 64500),     0,  50, True,   0, "192.0.2.42"),
          ("Corrie 2", 200, (64502, 64501, 64500),     0,  20, True,   0, "192.0.2.43"),
          ("Corrie 3", 200, (64502, 64501, 64500),     0,  20, False, 15, "192.0.2.44")]
RULES = [("highest local preference", lambda o: -o[1]),
         ("shortest AS path",         lambda o: len(o[2])),
         ("lowest origin",            lambda o: o[3]),
         ("lowest MED",               lambda o: o[4]),      # right here: only among offers of the same neighbor
         ("external before internal", lambda o: not o[5]),
         ("nearest way out",          lambda o: o[6]),
         ("lowest router ID",         lambda o: tuple(map(int, o[7].split("."))))]

if sys.argv[1:] not in ([], ["nomoney"]):
    sys.exit("Say nothing, or: nomoney")
left = list(OFFERS)
for name, value in RULES:
    if sys.argv[1:] and name == "highest local preference":
        continue
    if name == "lowest MED" and len({o[2][0] for o in left}) > 1:
        sys.exit("MED can't be compared: the offers come from different neighbors")
    best = min(map(value, left))
    left = [o for o in left if value(o) == best]
    print(f"{name:25} leaves {', '.join(o[0] for o in left)}")
    if len(left) == 1:
        break
