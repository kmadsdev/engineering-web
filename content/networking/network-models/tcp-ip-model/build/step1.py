# Step 1: a mail that promises nothing. Run: python3 step1.py
import hashlib
import random

CARD = 1448                                     # bytes of text on one card


def novel():
    """300 pages of 1,448 letters each."""
    return "".join((f"Page {n}. " + f"The sea was quiet on evening {n * n}. " * 60)[:CARD] for n in range(1, 301)).encode()


class Mail:
    """Carries single cards. It reads the address, and nothing else."""

    def __init__(self, seed=26):
        self.dice = random.Random(seed)

    def carry(self, cards):
        arrived = []
        for position, card in enumerate(cards):
            copies = self.dice.choices([0, 1, 2], [2, 97, 1])[0]      # 2 % lost, 1 % twice
            for _ in range(copies):
                arrived.append((position + self.dice.uniform(0, 3), card))
        return [card for _, card in sorted(arrived, key=lambda pair: pair[0])]      # some overtake others


def same(a, b):
    return hashlib.sha256(a).digest() == hashlib.sha256(b).digest()


if __name__ == "__main__":
    text = novel()
    cards = [text[i:i + CARD] for i in range(0, len(text), CARD)]
    arrived = Mail().carry(cards)
    print(f"written {len(cards)} cards, arrived {len(arrived)}, different ones {len(set(arrived))}")
    print("first pages in the editor's hands:", *[card.split(b".")[0].split()[1].decode() for card in arrived[:12]])
    print("the same novel:", same(text, b"".join(arrived)))
