# One copy of each word: what interning saves, and what "is" compares. Run: python3 intern.py
import sys

words = ["city-%03d" % i for i in range(1000)]
column = [words[i * 7919 % 1000] for i in range(1_000_000)]           # a column with a million rows
data = "\n".join(column).encode()

def size(texts):
    return sum(sys.getsizeof(t) for t in {id(t): t for t in texts}.values())

plain = data.decode().split("\n")                                     # each row becomes a new text
interned = [sys.intern(t) for t in data.decode().split("\n")]
assert plain == interned == column
for name, texts in (("as read", plain), ("interned", interned)):
    print("%-9s %9s texts, %5.1f MB, and 8.0 MB for the million addresses"
          % (name, format(len({id(t) for t in texts}), ","), size(texts) / 1e6))
a, b = plain[0], plain[1000]
print("two rows, both %s:  ==  %s,  is  %s,  is after interning  %s" % (a, a == b, a is b, sys.intern(a) is sys.intern(b)))
