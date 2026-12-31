# Step 4: three cards that repeat themselves. The hole gives itself away long before the timer rings.
# Run: python3 step4.py 7      python3 step4.py 7,9
import sys
from step1 import play, read
from step3 import LearningSender


class CountingSender(LearningSender):
    def __init__(self, *args, **options):
        self.repeats = 0
        super().__init__(*args, **options)

    def card(self, upto, also):
        before = self.upto
        super().card(upto, also)
        if upto > before:
            self.repeats = 0
        elif upto == before and upto < len(self.sent):
            self.repeats += 1
            if self.repeats == 3 and upto >= self.goal:
                self.goal = len(self.sent)           # one repair at a time: up to here
                self.send(upto + 1, f"three more cards say 'up to {upto}'")


if __name__ == "__main__":
    play(CountingSender, read(sys.argv[1] if len(sys.argv) > 1 else "7"))
