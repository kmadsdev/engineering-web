# Exercise 3: two coaches. Each looks at two boards, adds something to the note, and writes on two.
from step2 import Copy, write
from step3 import read

def plan(names):
    a, b, c = Copy("A", 8, "18:00"), Copy("B", 8, "18:00"), Copy("C", 8, "18:00")
    _, (number, words), _ = read([a, b], 0)                      # Ferran looks
    _, (number2, words2), _ = read([b, c], 0)                    # Zita looks, before he has written
    done = [write([a, b, c], 1, number + 1, words + names[0], need=2),
            write([a, b, c], 1, number2 + 1, words2 + names[1], need=2)]
    return done, {read(pair, 100)[1] for pair in [(a, b), (a, c), (b, c)]}

done, seen = plan([" bring fins", " in lane 4"])
print("both writes done:", all(done), "  every reader sees:", seen)
