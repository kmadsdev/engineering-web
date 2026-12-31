# The bytes of a text as Python keeps it. Run: python3 bytes.py
import ctypes, struct, sys, unicodedata

def dump(name, text):
    size = sys.getsizeof(text)
    raw = ctypes.string_at(id(text), size)
    head = 40 if text.isascii() else 56          # CPython 3.12 and later
    units = size - head
    width = units // (len(text) + 1)
    print("%s: len %d, %d bytes = %d header + %d x %d" % (name, len(text), size, head, len(text) + 1, width))
    for i in range(0, size, 16):
        part = raw[i:i + 16]
        # the first 16 bytes hold a counter and an address, other in each run
        shown = part.hex(" ") if i else "-- counter of users --  -- address of type --"
        if i == 32:                              # 7 bytes behind the marks are unused: leftovers
            shown = shown[:2] + " --" * 7 + shown[23:]
        print("  %3d  %s" % (i, shown))
    assert struct.unpack_from("<q", raw, 16)[0] == len(text)
    return raw

if sys.version_info < (3, 12):
    sys.exit("The header of a text has this form since Python 3.12. You have " + sys.version.split()[0])
if __name__ == "__main__":
    dump("Zoe, no dots", "".join(["Zo", "e"]))
    dump("Zoe with one piece", "".join(["Zo", "\u00eb"]))
    dump("Zoe with two pieces", unicodedata.normalize("NFD", "Zo\u00eb"))
    dump("the family", "".join(["\U0001F468\u200D\U0001F469\u200D", "\U0001F467\u200D\U0001F466"]))
