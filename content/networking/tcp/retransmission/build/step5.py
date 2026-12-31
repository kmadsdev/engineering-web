# Step 5: the sender reads the second half of the card, "I also have ...", and sees every hole at once.
# Run: python3 step5.py 7,9
import sys
from step1 import play, read
from step3 import LearningSender


class SackSender(LearningSender):
    def __init__(self, *args, **options):
        self.there, self.repaired = set(), set()     # confirmed out of order, sent again
        super().__init__(*args, **options)

    def card(self, upto, also):
        super().card(upto, also)
        for a, b in also:
            self.there.update(range(a, b + 1))
        self.look()

    def look(self):
        for n in range(self.upto + 1, max(self.there, default=0)):
            above = sum(1 for m in self.there if m > n)
            if n not in self.there and n not in self.repaired and above >= 3:
                self.repaired.add(n)
                self.send(n, f"{above} later ones are there")


if __name__ == "__main__":
    play(SackSender, read(sys.argv[1] if len(sys.argv) > 1 else "7,9"))
