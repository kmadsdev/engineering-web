# Exercise 2: Ferran's bicycle breaks down after the first board. He tells everybody that it didn't work.
from step2 import Copy, write
from step3 import read

a, b, c = Copy("A"), Copy("B", closed=(0, 60_000)), Copy("C", closed=(0, 60_000))
done = write([a, b, c], 0, 8, "18:00", need=2)
print("write:", "done" if done else "not enough answers, reported as failed")
t = 60_000
for asked in [(b, c), (a, b), (b, c)]:
    _, (number, words), repaired = read(asked, t)
    print(f"{asked[0].name} + {asked[1].name}: note {number}, {words}. repaired: {', '.join(repaired) or 'nothing'}")
    t += 1000
