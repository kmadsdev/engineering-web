# Exercise 3: fifty questions at once, for fifty groups. One flush for all, and still no yes too early.
from step1 import Disk

class Counting(Disk):
    flushes = 0
    def flush(self):
        super().flush()
        self.flushes += 1

def batch(disk, questions, say):
    for group, who in questions:
        disk.write((group, 8, who));      yield
    disk.flush();                         yield
    for question in questions:
        say(question);                    yield

def one_by_one(disk, questions, say):
    for question in questions:
        yield from batch(disk, [question], say)

QUESTIONS = [(group, "S2") for group in range(50)]
for way in (one_by_one, batch):
    stops = 0
    while True:                                # stop after 0, 1, 2 ... instructions
        disk, said = Counting(), []
        run = way(disk, QUESTIONS, said.append)
        ended = sum(1 for _, _ in zip(range(stops), run)) < stops
        disk.power_cut()
        for group, who in said:                # every yes that left the house is in the book
            assert (group, 8, who) in disk.flash
        if ended:
            break
        stops += 1
    print(f"{way.__name__:10} {disk.flushes:3} flushes, {stops:4} stops tried, no yes without its line")
