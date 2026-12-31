# The five code points that crashed iOS before 11.2.6, by name. Nothing is drawn. Run: python3 telugu.py
import unicodedata

text = "\u0c1c\u0c4d\u0c1e\u200c\u0c3e"
for c in text:
    print("U+%04X  %-10s %s" % (ord(c), c.encode().hex(" "), unicodedata.name(c)))
print("%d code points, %d bytes in UTF-8, %d UTF-16 units" % (len(text), len(text.encode()), len(text.encode("utf-16-le")) // 2))
if hasattr(unicodedata, "iter_graphemes"):
    print("graphemes: %d" % len(list(unicodedata.iter_graphemes(text))))
