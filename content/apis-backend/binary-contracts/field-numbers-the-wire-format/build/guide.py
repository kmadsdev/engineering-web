# The bytes printed in the official encoding guide, against steps 1 to 4. Run: python3 guide.py
from step2 import body, encode
from step4 import Strict

TEST1, TEST2 = {1: ("a", "int64")}, {2: ("b", "string")}
TEST4 = {4: ("d", "string"), 5: ("e", ["int64"])}
EXAMPLES = [(TEST1, {"a": 150}, "08 96 01"),
            (TEST2, {"b": "testing"}, "12 07 74 65 73 74 69 6e 67"),
            ({3: ("c", TEST1)}, {"c": {"a": 150}}, "1a 03 08 96 01")]
for card, message, text in EXAMPLES:
    assert encode(card, message).hex(" ") == text and Strict(bytes.fromhex(text)).message(card) == message
    print("same bytes, same message:", text)

assert body("int64", -2).hex(" ") == "fe ff ff ff ff ff ff ff ff 01"
print("same bytes: -2 as ten bytes")
for number, code in (0, 0), (-1, 1), (1, 2), (-2, 3), (0x7fffffff, 0xfffffffe), (-0x80000000, 0xffffffff), (-500, 999):
    assert body("sint64", number) == body("int64", code)
print("same numbers: 7 of ZigZag")

want = {"d": "hello", "e": [1, 2, 3]}
text = "22 05 68 65 6c 6c 6f 2a 03 01 02 03"
hello = "22 05 68 65 6c 6c 6f"
for way in text, f"28 01 28 02 {hello} 28 03", f"2a 02 01 02 {hello} 2a 01 03":
    assert Strict(bytes.fromhex(way)).message(TEST4) == want
assert Strict(bytes.fromhex("28 01 2a 01 02 28 03")).message(TEST4) == {"e": [1, 2, 3]}
print("same list from 3 different messages: [1, 2, 3]")
