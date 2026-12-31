# Exercise 4: 5,000 random evenings with crashes, wet ink and leaders that lack lines. Are the books the same afterwards?
import random
from step4 import by_board, copy_all, join
from step5 import Dated, by_shift

def evening(rng, rule):
    clerks = [Dated(name, [(1, "doors open")]) for name in "RTI"]
    leader, shift, sale = clerks[0], 1, 0
    for _ in range(rng.randint(3, 12)):
        for _ in range(rng.randint(0, 3)):
            sale += 1
            leader.book.append((shift, f"sale {sale}"))
        for c in clerks:
            if c is not leader and rng.random() < 0.6:    # some copy a part, some nothing
                c.book += leader.book[c.end():c.end() + rng.randint(1, 3)]
                c.board = min(c.end(), leader.end())
        if rng.random() < 0.3:                            # wet ink: the last lines are gone
            c = rng.choice(clerks)
            c.book = c.book[:max(1, c.end() - rng.randint(1, 2))]
        leader, shift = rng.choice(clerks), shift + 1     # anybody may lead next, also one who lacks lines
        for c in clerks:
            if c is not leader:
                shared = next((n for n, (a, b) in enumerate(zip(c.book, leader.book)) if a != b), min(c.end(), leader.end()))
                if rule is by_shift:
                    assert by_shift(c, leader) == shared   # never strikes a line that both have, never keeps another
                join(c, leader, rule)
    for c in clerks:
        if c is not leader:
            copy_all(c, leader)
    return all(c.book == leader.book for c in clerks)

for rule in (by_board, by_shift):
    rng = random.Random(97)
    same = sum(evening(rng, rule) for _ in range(5000))
    print(f"{rule.__name__:<9} {same:>5} of 5,000 evenings end with three equal books")
