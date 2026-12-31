# Exercise 3: Ragnhild squeezes the inside of a sheet. Jarle's code stays as it is, because he passes on what he got.
import json, os, struct, tempfile, zlib
from step1 import OUTSIDE, birds, sheet
from step2 import Folder


def squeezed(clicks):
    _, count, _, _ = OUTSIDE.unpack_from(sheet(clicks))
    inside = zlib.compress(sheet(clicks)[OUTSIDE.size:], 6)
    return OUTSIDE.pack(-1, count, len(inside), zlib.crc32(inside)) + inside


def opened(raw):                                                          # the reader's side, one sheet
    number, count, size, _ = OUTSIDE.unpack_from(raw)
    inside = zlib.decompress(raw[OUTSIDE.size:OUTSIDE.size + size])
    return list(birds(OUTSIDE.pack(number, count, len(inside), 0) + inside))


clicks = [json.dumps({"customer": f"c{i * 7919 % 100003}", "page": "/product/" + str(i * 104729 % 1000003), "at": 1797850000000 + i * 5,
                      "agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)", "country": "PT", "referrer": "/search?q=shoes"})
          for i in range(1600)]
plain = sum(len(sheet([c])) for c in clicks)
with tempfile.TemporaryDirectory() as home:
    for full in (1, 16, 100):
        folder = Folder(os.path.join(home, str(full)))
        for i in range(0, 1600, full):
            folder.put(squeezed(clicks[i:i + full]))
        first = opened(folder.read(0, most=1))
        assert folder.next == 1600 and first == list(enumerate(clicks[:full]))
        print(f"{full:3} clicks on a sheet: {round(100 * folder.end / plain, -1):3.0f} % of the bytes, rounded to tens")
