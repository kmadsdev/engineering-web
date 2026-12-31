# Step 4: Egon helps. He throws away cards that look wrong to him.
# Run: python3 step4.py digits, or letters, envelopes, block, flag, cure
import hashlib
import sys
from step1 import Mail, novel, same
from step2 import Transport, checksum


class Egon(Mail):
    """A station that has learned what cards look like today."""

    def carry(self, cards):
        return super().carry([card for card in cards if self.looks_right(card)])

    def looks_right(self, card):
        if card[2:5].isdigit():                     # an open card: the page number has digits
            return True
        return card[:2] == b"E1"                    # an envelope: all he has ever seen begin like this


class Letters(Transport):
    """The new way to number: aab, aac, aad ..."""

    def write(self, number, page):
        name = bytes(97 + number // base % 26 for base in (676, 26, 1))
        return checksum(name + b" " + page).to_bytes(2, "big") + name + b" " + page

    def read(self, card):
        if len(card) < 6 or checksum(card[2:]) != int.from_bytes(card[:2], "big"):
            return None
        a, b, c = (letter - 97 for letter in card[2:5])
        return a * 676 + b * 26 + c, card[6:]


class Envelopes(Letters):
    """The same cards in an envelope. A toy cipher: never use it for real secrets."""
    outside, key = b"E1", b"only Konrad and Elsa know this"

    def scramble(self, data, nonce):
        stream = b"".join(hashlib.sha256(self.key + nonce + bytes([i])).digest() for i in range(len(data) // 32 + 1))
        return bytes(a ^ b for a, b in zip(data, stream))

    def write(self, number, page):
        nonce = hashlib.sha256(self.key + number.to_bytes(4, "big")).digest()[:8]
        return self.outside + nonce + self.scramble(super().write(number, page), nonce)

    def read(self, card):
        return super().read(self.scramble(card[10:], card[2:10]))


class Flag(Envelopes):
    outside = b"E3"                                 # one bit changes on the outside: 31 becomes 33


class Strict(Egon):
    """New orders: no envelopes at all. The old kind he knows at once, a strange one only after ten."""
    strange = 0

    def looks_right(self, card):
        if card[2:5].isdigit():
            return True
        self.strange += card[:2] != b"E1"
        return card[:2] != b"E1" and self.strange <= 10


def with_way_back(mail, kind, text, always):
    """Try the new way, and go back to open cards if it fails: at the start only, or always."""
    new = kind(mail, say)
    result = new.send(text, rounds=3)
    if result is None and (always or not new.shelf):
        print("back to open cards with digits")
        result = Transport(mail, say).send(text)
    return result


def say(line):
    print(line[:88])


if __name__ == "__main__":
    what, text = (sys.argv + ["digits"])[1], novel()
    if what not in ("digits", "letters", "envelopes", "block", "flag", "cure"):
        sys.exit("choose digits, letters, envelopes, block, flag or cure")
    if what in ("digits", "letters", "envelopes"):
        kind = {"digits": Transport, "letters": Letters, "envelopes": Envelopes}[what]
        result = kind(Egon(), say).send(text, rounds=3)
    else:                                           # block, flag, cure
        result = with_way_back(Strict(), Envelopes if what == "block" else Flag, text, always=what == "cure")
    print("the same novel:", result is not None and same(text, result))
