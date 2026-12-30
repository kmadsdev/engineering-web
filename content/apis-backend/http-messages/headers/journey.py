# The times of the slow motion: when each machine has the header lines, and what it does. Run: python3 journey.py
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "build"))
from step1 import read_head, values
from step4 import BRUNO, client_ip, journey

PHONE_CDN, CDN_GATEWAY, GATEWAY_SERVICE = 5.0, 35.0, 0.5         # ms, one way (set)
PASS_ON, CHECK_TOKEN, ANSWER = 0.1, 0.4, 5.0                     # ms of work (set)
moves = [(PHONE_CDN, "CDN receives"), (PASS_ON, "CDN sends on"), (CDN_GATEWAY, "gateway receives"), (CHECK_TOKEN, "gateway sends on"),
         (GATEWAY_SERVICE, "service receives"), (ANSWER, "service answers"), (GATEWAY_SERVICE + PASS_ON + CDN_GATEWAY + PASS_ON + PHONE_CDN, "answer is there")]
t = 0.0
print(f"{t:5.1f} ms  Bruno sends")
for ms, what in moves:
    t += ms
    print(f"{t:5.1f} ms  {what}")
assert round(t, 1) == round(2 * (5 + 35 + 0.5) + 0.1 + 0.4 + 5 + 0.1 + 0.1, 1) == 86.7
heads = journey(BRUNO, "198.51.100.7")
print("header lines at each stop:", ", ".join(str(len(read_head(h.encode())[1])) for h in heads))
print("caller:", client_ip("10.20.0.8", values(read_head(heads[2].encode())[1], "x-forwarded-for")[0]))
