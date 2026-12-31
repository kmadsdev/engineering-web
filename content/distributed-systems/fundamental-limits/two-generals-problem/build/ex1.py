# Exercise 1: 20 % loss and 5 tries. How often is it still silent, and how often was the card charged
# then? Formula and 2,000,000 simulated purchases. Run: python3 ex1.py
import random
loss, tries, runs = 0.20, 5, 2_000_000
silent = (1 - (1 - loss) ** 2) ** tries
untouched = loss ** tries
print(f"formula:   silent {silent:.3%}, of these charged {1 - untouched / silent:.1%}")

random.seed(805)
n_silent = n_charged = 0
for _ in range(runs):
    charged = False
    for _ in range(tries):
        if random.random() >= loss:
            charged = True
            if random.random() >= loss:
                break
    else:
        n_silent += 1
        n_charged += charged
print(f"simulated: silent {n_silent / runs:.3%}, of these charged {n_charged / n_silent:.1%}")
