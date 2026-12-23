# Nurses may fetch everything except what stands in the cabinet "locked"
from step2 import decide
SHEETS = [{"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
          {"Sid": "NotTheLockedOnes", "Effect": "Deny", "Principal": "ward-nurse", "Resource": "medicine/locked/*"}]
for what in ("medicine/aspirin", "medicine/locked/morphine"):
    print(what, "->", decide({"Principal": "ward-nurse", "Action": "fetch", "Resource": what}, SHEETS))
