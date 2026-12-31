# Takes a real reversal message apart: the example "Host-Data-Capture Purchase Reversal Request" that
# Worldpay prints in its ISO 8583 Reference Guide V2.46, p. 127. Card and shop are left out here.
# Run: python3 reversal.py
HEAD = "538204040420B23844812AE0801600000040000000000000000000000062251223161425004923161239122359129010000A1042000314"
TAIL = "F0F2020000492212231612390104200031400000000000"
NAMES = {3: ("what", 6), 4: ("amount, in cents", 12), 7: ("sent: month, day, time", 10), 11: ("number of this message", 6),
         12: ("time in the shop", 6), 13: ("date in the shop", 4), 18: ("kind of shop", 4), 22: ("how the card was read", 4), 25: ("condition", 2)}

print(HEAD[:44], "\n" + HEAD[44:98])
print("... card and shop ...\n" + TAIL, "\n")
print("header ", HEAD[:8])
print("type   ", HEAD[8:12])
bitmap = HEAD[12:44]
print("bitmap ", bitmap[:16], bitmap[16:])
bits = bin(int(bitmap, 16))[2:].zfill(128)
fields = [i + 1 for i, bit in enumerate(bits) if bit == "1" and i > 0]
print("fields ", *fields)
at = 44
for field in fields:
    if field not in NAMES:
        break
    name, digits = NAMES[field]
    print(f"{field:5}   {HEAD[at:at + digits]:14} {name}")
    at += digits
print("  ...")
reason, original = bytes.fromhex(TAIL[:4]).decode("cp500"), TAIL[4:]
print(f"   63   {reason:14} why")
print(f"   90   {original}")
start = 0
for name, digits in (("type", 4), ("number", 6), ("sent", 10), ("who asked", 11), ("who passed it on", 11)):
    print(f"          {original[start:start + digits]:12} {name} of the original" if name != "who asked" and name != "who passed it on"
          else f"          {original[start:start + digits]:12} {name}")
    start += digits
assert start == 42 == len(original) and fields[-1] == 90
seconds = lambda t: int(t[0:2]) * 3600 + int(t[2:4]) * 60 + int(t[4:6])
print("reversal sent", seconds("161425") - seconds("161239"), "s after the original")
