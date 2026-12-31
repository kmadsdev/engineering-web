# Step 6: the test. 1,000 crashes at random moments, for each of the four ways.
import random
from step5 import play

if __name__ == "__main__":
    for wait in (True, False):
        for tray in (True, False):
            rng = random.Random(84)
            ends = [play(wait, tray, crash=round(rng.uniform(3, 30), 2)) for _ in range(1000)]
            wrong = [off for _, off, _ in ends if off]
            twice = sum(letters > 1 for *_, letters in ends)
            never = sum(letters < 1 for *_, letters in ends)
            print(f"{'chips are waited for' if wait else 'nobody waits':20}  {'cards in the tray' if tray else 'cards at once':18}"
                  f" wrong sums: {len(wrong):3}, up to {max(wrong, default=0) / 100:+.2f}   two cards: {twice:3}   no card: {never}")
            assert never == 0 and (not wait or not wrong) and (not tray or not twice)
