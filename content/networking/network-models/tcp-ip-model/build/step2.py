# Step 2: numbers, "17 is missing", and a checksum. The mail stays as it is.
# Run: python3 step2.py, or python3 step2.py bad
import sys
from step1 import CARD, Mail, novel, same


def checksum(data):
    """The internet checksum: a sum of 16-bit words."""
    data += b"\0" * (len(data) % 2)
    total = sum(int.from_bytes(data[i:i + 2], "big") for i in range(0, len(data), 2))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total ^ 0xFFFF


class BadStation(Mail):
    """The same mail, but one station has a bad memory."""
    seen = 0

    def carry(self, cards):
        out = []
        for card in super().carry(cards):
            self.seen += 1
            card = bytearray(card)
            if self.seen % 100 == 50:
                card[700] ^= 4                                                  # one bit flips
            if self.seen % 150 == 60:
                card[600:602], card[640:642] = card[640:642], card[600:602]     # two words change places
            out.append(bytes(card))
        return out


class Transport:
    """Konrad and Elsa: number the cards, ask for what's missing, repeat it."""

    def __init__(self, mail, say=print):
        self.mail, self.say, self.shelf = mail, say, {}

    def write(self, number, page):
        body = b"%03d " % number + page
        return checksum(body).to_bytes(2, "big") + body

    def read(self, card):
        if len(card) < 6 or checksum(card[2:]) != int.from_bytes(card[:2], "big") or not card[2:5].isdigit():
            return None                             # damaged: as good as lost
        return int(card[2:5]), card[6:]

    def send(self, text, rounds=6):
        pages = {n + 1: text[i:i + CARD] for n, i in enumerate(range(0, len(text), CARD))}
        missing, shelf = list(pages), {}
        self.shelf = shelf
        for turn in range(1, rounds + 1):
            arrived = self.mail.carry([self.write(n, pages[n]) for n in missing])
            good = [card for card in map(self.read, arrived) if card]
            shelf.update(good)                      # a second copy just takes the same place
            sent, missing = len(missing), [n for n in pages if n not in shelf]
            self.say(f"round {turn}: sent {sent}, arrived {len(arrived)}, damaged {len(arrived) - len(good)}, missing now: {missing or 'none'}")
            if not missing:
                return b"".join(shelf[n] for n in sorted(shelf))
        return None                                 # the honest answer: it didn't work


if __name__ == "__main__":
    text = novel()
    mail = BadStation() if "bad" in sys.argv else Mail()
    result = Transport(mail).send(text)
    print("the same novel:", same(text, result))
    if "bad" in sys.argv:
        print("wrong letters that no checksum saw:", sum(a != b for a, b in zip(text, result)))
