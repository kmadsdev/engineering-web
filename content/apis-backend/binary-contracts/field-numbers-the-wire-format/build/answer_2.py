# Exercise 2: a list with one tag for all its numbers. Run: python3 answer_2.py
from step2 import body, encode
from step4 import Strict

def pack(number, values):
    return body("int64", number << 3 | 2) + body("bytes", b"".join(body("int64", v) for v in values))

if __name__ == "__main__":
    assert pack(5, [1, 2, 3]).hex(" ") == "2a 03 01 02 03"          # as printed in the guide
    card, sacks = {3: ("sacks", ["int64"])}, [n % 100 for n in range(100)]
    single, packed = encode(card, {"sacks": sacks}), pack(3, sacks)
    print(len(single), "bytes one by one,", len(packed), "bytes packed")
    assert Strict(single).message(card) == Strict(packed).message(card) == {"sacks": sacks}
