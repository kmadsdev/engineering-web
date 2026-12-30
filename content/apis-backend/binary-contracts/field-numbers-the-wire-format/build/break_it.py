# Break it: a number used twice, and a message that's cut. Run: python3 break_it.py reuse | reserve | cut
import sys
from step2 import NEW, SEED, encode, order, wilma
from step4 import Strict

telegram = encode(SEED, wilma)                                   # written with the old card
if sys.argv[1:] == ["reuse"]:
    REUSED = {**SEED, 5: ("fertilizer", "int64")}
    print("Wilma means:     ", wilma)
    print("Mr. Tanaka reads:", Strict(telegram).message(REUSED))
if sys.argv[1:] == ["reserve"]:
    RESERVED = {**SEED, 7: ("fertilizer", "int64")}
    del RESERVED[5]                                              # crossed out, never used again
    read = Strict(telegram).message(RESERVED)
    print("Mr. Tanaka reads:", read)
    assert "fertilizer" not in read and read["?"].hex(" ") == "28 30"
if sys.argv[1:] == ["cut"]:
    data, good = encode(NEW, order), []
    for size in range(len(data)):
        try:
            Strict(data[:size]).message(NEW)
            good.append(size)
        except ValueError:
            pass
    print(f"{len(data)} ways to cut {len(data)} bytes, {len(good)} are read without an error: {good}")
    assert good == [0, 14, 16, 21, 24, 39, 57, 72]               # the borders of the page's dump
    half = Strict(data[:good[-2]]).message(NEW)
    print(f"the first {good[-2]} bytes: total {half['total']}, items", [i["sku"] for i in half["items"]])
