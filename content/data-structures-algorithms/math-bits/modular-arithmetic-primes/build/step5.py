"""Step 5: check digits of books and bank accounts."""
import re

def isbn10(text):
    s = text.replace("-", "")
    if not re.fullmatch("[0-9]{9}[0-9X]", s):
        return False
    digits = [10 if c == "X" else int(c) for c in s]
    return sum((10 - i) * d for i, d in enumerate(digits)) % 11 == 0

def isbn13(text):
    s = text.replace("-", "")
    return bool(re.fullmatch("[0-9]{13}", s)) and sum((1, 3)[i % 2] * int(c) for i, c in enumerate(s)) % 10 == 0

def iban_remainder(text):
    s = text.replace(" ", "")
    if not re.fullmatch("[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}", s):
        raise ValueError("not the form of an IBAN")
    remainder = 0
    for c in s[4:] + s[:4]:                          # country and check digits go to the end
        for digit in str(int(c, 36)):                # A is 10, B is 11 ... Z is 35
            remainder = (remainder * 10 + int(digit)) % 97
    return remainder

def iban(text):
    try:
        return iban_remainder(text) == 1 and text.replace(" ", "")[2:4] not in ("00", "01", "99")
    except ValueError:
        return False

if __name__ == "__main__":
    for check, text in ((isbn10, "026204630X"), (isbn10, "026240630X"), (isbn13, "9780262046305"),
                        (isbn13, "9780262046350"), (iban, "DE89 3704 0044 0532 0130 00"),
                        (iban, "DE89 3704 0044 0523 0130 00"), (iban, "DE89 3704 0044 0532 0180 00")):
        print(f"{check.__name__:7} {text:28} {'accepted' if check(text) else 'refused'}")
