# Step 4: a reader for messages from strangers. Run: python3 step4.py
from step2 import NEW, encode, order
from step3 import Reader

class Strict(Reader):
    MAX_DEPTH, MAX_SIZE = 100, 1_000_000

    def varint(self):
        end = self.pos
        while end < len(self.data) and self.data[end] > 127:
            end += 1
        if end >= len(self.data):
            raise ValueError("cut in the middle of a varint")
        if end - self.pos >= 10:
            raise ValueError("varint longer than 10 bytes")
        return super().varint() & 2**64 - 1

    def take(self, n):
        if n > len(self.data) - self.pos:
            raise ValueError(f"needs {n} bytes, {len(self.data) - self.pos} are left")
        return super().take(n)

    def value(self, number, wire):
        if not 1 <= number < 2**29:
            raise ValueError(f"field number {number}")
        if wire != 3:
            return super().value(number, wire)
        self.depth += 1                         # an old group: skip to its end, whatever is inside
        self.check_depth()
        while True:
            tag = self.varint()
            if tag & 7 == 4:
                break
            self.value(tag >> 3, tag & 7)
        if tag >> 3 != number:
            raise ValueError(f"group {number} ends as {tag >> 3}")
        self.depth -= 1

    def message(self, card, message=None):
        self.check_depth()
        if len(self.data) > self.MAX_SIZE:
            raise ValueError(f"longer than {self.MAX_SIZE:,} bytes")
        return super().message(card, message)

    def check_depth(self):
        if self.depth > self.MAX_DEPTH:
            raise ValueError(f"nested deeper than {self.MAX_DEPTH}")

BAD = [("cut in a varint", "20 be"), ("a varint of 11 bytes", "20" + " 80" * 10 + " 01"),
       ("a length that lies", "0a 05 61"), ("field number 0", "00 01"),
       ("wire type 6", "26 01"), ("wire type 7", "27 01"),
       ("fixed32 cut short", "3d 01 02"), ("fixed64 cut short", "39 01 02 03 04"),
       ("a group without an end", "3b 08 01"), ("a group that ends as another", "3b 44"),
       ("an end without a group", "3c"), ("text that isn't UTF-8", "0a 01 ff"),
       ("50,000 groups in groups", "3b" * 50_000), ("600,000 unknown fields", "3801" * 600_000)]

if __name__ == "__main__":
    for title, text in BAD:
        answers = []
        for reader in Reader, Strict:
            try:
                answers.append(f"reads {reader(bytes.fromhex(text)).message(NEW)}"[:36])
            except (ValueError, IndexError) as error:
                answers.append("refuses: " + str(error).split(":")[0].replace("'utf-8' codec can't decode ", ""))
        print(f"{title:30}step 3 {answers[0]:38} step 4 {answers[1]}")
        assert answers[1].startswith("refuses")
    data = encode(NEW, order)
    assert Strict(data).message(NEW) == order
