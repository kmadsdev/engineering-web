# The slow motion: payment 7001 is charged back, and three old apps read it. All times are set. Run: python3 film.py
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "build"))
from step1 import ansel
from step2 import strict
from step3 import halle
WAY, LOOK, DECIDE = 40, 1, 1                    # ms: one way between app and server, the server's work, the app's work
message = bytes([1 << 3, 7001 & 127 | 128, 7001 >> 7, 2 << 3, 6])      # field 1: the payment, field 2: the status
assert message.hex() == "08d9361006" and (message[1] & 127) + (message[2] << 7) == 7001
def crash(number):
    try: return strict(number)
    except ValueError as e: return f"the app closes ({e})"
t = 0
print(f"{t:3} ms  the apps ask for payment 7001")
t += WAY; print(f"{t:3} ms  the question is at the server")
t += LOOK; print(f"{t:3} ms  the server answers: {message.hex(' ')}")
t += WAY; print(f"{t:3} ms  the answer is at the apps, the last byte is {message[-1]}")
t += DECIDE
for who, app in (("Ansel's app", ansel), ("Halle's app", halle), ("a third app", crash)): print(f"{t:3} ms  {who}: {app(message[-1])}")
