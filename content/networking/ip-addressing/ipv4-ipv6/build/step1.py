# Step 1: an address is a number. Read both spellings, print the one official spelling.
# Run: python3 step1.py, or python3 step1.py ADDRESS ADDRESS ...
import sys

DIGITS, HEX = "0123456789", "0123456789abcdefABCDEF"

def read4(text):
    parts = text.split(".")
    if len(parts) != 4:
        raise ValueError("IPv4 needs four numbers")
    number = 0
    for part in parts:
        if not part or len(part) > 3 or any(c not in DIGITS for c in part):
            raise ValueError("not a number from 0 to 255: " + repr(part))
        if int(part) > 255 or (len(part) > 1 and part[0] == "0"):
            raise ValueError("not a number from 0 to 255: " + repr(part))
        number = number * 256 + int(part)
    return number

def groups6(text):
    if text == "":
        return []
    groups = text.split(":")
    if "." in groups[-1]:                       # ::ffff:192.0.2.10
        low = read4(groups.pop())
        groups += ["%x" % (low >> 16), "%x" % (low & 0xffff)]
    for g in groups:
        if not 1 <= len(g) <= 4 or any(c not in HEX for c in g):
            raise ValueError("not a group of 1 to 4 hex digits: " + repr(g))
    return [int(g, 16) for g in groups]

def read6(text):
    if text.count("::") > 1 or ":::" in text:
        raise ValueError(":: may stand only once")
    if "::" in text:
        left, right = text.split("::")
        if "." in left:
            raise ValueError("dots only at the end")
        left, right = groups6(left), groups6(right)
        if len(left) + len(right) > 7:
            raise ValueError("no room left for ::")
        groups = left + [0] * (8 - len(left) - len(right)) + right
    else:
        groups = groups6(text)
        if len(groups) != 8:
            raise ValueError("IPv6 needs eight groups or ::")
    number = 0
    for g in groups:
        number = number * 65536 + g
    return number

def read(text):
    return (6, read6(text)) if ":" in text else (4, read4(text))

def show(version, number):
    if version == 4:
        return ".".join(str(number >> shift & 255) for shift in (24, 16, 8, 0))
    if number >> 32 == 0xffff:                  # an IPv4 address inside keeps its dots
        return "::ffff:" + show(4, number & 0xffffffff)
    groups = [number >> shift & 0xffff for shift in range(112, -1, -16)]
    best, length = 0, 1                         # a single zero group stays "0"
    for start in range(8):
        end = start
        while end < 8 and groups[end] == 0:
            end += 1
        if end - start > length:                # the first of the longest runs wins
            best, length = start, end - start
    words = ["%x" % g for g in groups]
    if length == 1:
        return ":".join(words)
    return ":".join(words[:best]) + "::" + ":".join(words[best + length:])

if __name__ == "__main__":
    for text in sys.argv[1:] or ["198.51.100.80", "2001:0DB8:0080:0:0:0:0:0080",
                                 "2001:db8:0:1:1:1:1:1", "::FFFF:c000:020a", "198.51.100", "2001:db8::1::2"]:
        try:
            version, number = read(text)
            print("%-28s IPv%d  %-22s %d" % (text, version, show(version, number), number))
        except ValueError as reason:
            print("%-28s refused: %s" % (text, reason))
