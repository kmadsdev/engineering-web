"""An IBAN divided by 97 by hand, in pieces that fit on paper. Run: python3 iban.py"""
text = "DE89 3704 0044 0532 0130 00".replace(" ", "")         # the example in SWIFT's registry
moved = text[4:] + text[:4]
digits = "".join(str(int(c, 36)) for c in moved)
print(text, "->", moved, "->", digits)
rest, pieces = "", [digits[:9]] + [digits[i:i + 7] for i in range(9, len(digits), 7)]
for piece in pieces:
    number = int(rest + piece)
    print(f"{rest or '-':>2} and {piece:9}  {number:>9} = {number // 97:>7} x 97 + {number % 97:2}")
    rest = f"{number % 97:02}"
assert int(rest) == int(digits) % 97 == 1
