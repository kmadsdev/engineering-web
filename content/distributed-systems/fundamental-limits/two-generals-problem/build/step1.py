# Step 1: two boats, one net, and lamps in the fog. The Inês signals "pull at six" n times and
# pulls at six. The Marlin pulls if it has seen the plan at least once. Run: python3 step1.py
import random

def light_gets_through(loss):
    return random.random() >= loss

def evening(signals, loss):
    """Is the net torn? It is if exactly one boat pulls."""
    ines_pulls = True
    marlin_pulls = any([light_gets_through(loss) for _ in range(signals)])
    return ines_pulls != marlin_pulls

if __name__ == "__main__":
    random.seed(805)
    evenings = 200_000
    print("lights lost   signals   torn nets in 200,000 evenings   by the formula")
    for loss in (0.10, 0.50):
        for signals in (1, 3, 9):
            torn = sum(evening(signals, loss) for _ in range(evenings))
            expected = evenings * loss ** signals
            print(f"{loss:11.0%} {signals:9} {torn:19,} {expected:27,.4f}")
            assert abs(torn - expected) < 5 * (expected + 1) ** 0.5
