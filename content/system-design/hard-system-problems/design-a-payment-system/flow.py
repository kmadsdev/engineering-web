# One payment, millisecond by millisecond: python3 flow.py [cash]. All durations are set values of the reference table.
import sys
WAY, COMMIT, FRAUD, BANK, PATIENCE, LIMIT = 40, 5, 80, 400, 10_000, 30_000
cash, t, rows = "cash" in sys.argv, 0, []
def say(who, what): rows.append((t, who, what))
say("shop", "sends POST with key 8412907-pay")
t += WAY; arrived = t; say("Skiff", "the request is here")
t += COMMIT; say("Skiff", "payment and key are saved")
t += FRAUD + COMMIT; sent = t; say("Skiff", "attempt 8412907-1 saved as sent, call to Alder")
t += BANK; say("Alder", "books 42.90, says yes, the yes gets lost")
t += BANK; say("Skiff", "an answer usually comes now")
t = arrived + PATIENCE; say("Skiff", "tells the shop: processing")
if cash: t += WAY + 2_000; say("shop", "Mr. Lindqvist has paid another way, the shop asks Skiff to cancel")
t = sent + LIMIT; expired = t
if not cash: say("Skiff", "30 s of silence, attempt is saved as unknown")
if cash: t = arrived + PATIENCE + WAY + 2_000 + WAY
t += COMMIT; say("Skiff", "asks Alder: what became of 8412907-1?" if not cash else "8412907-1 saved as unwanted, 0400 to Alder: undo it")
t += BANK; say("Alder", "finds it: yes" if not cash else "finds the yes and takes it back")
t += BANK; say("Skiff", "yes is here" if not cash else "0410: reversed")
t += COMMIT; say("Skiff", "yes, 3 entries and message 1 in one commit" if not cash else "canceled and message 1 in one commit")
if not cash: assert t - expired == 810
t += WAY; say("shop", "message 1, order is paid; its thanks get lost" if not cash else "message 1: canceled")
if not cash: t += 5_000; say("shop", "message 1 again, known, nothing happens")
if not cash: t = sent + 45_600; say("Skiff", "Alder's first yes arrives, the book says yes already")
for ms, who, what in rows: print(f"{ms:>7,}  {who:6} {what}")
