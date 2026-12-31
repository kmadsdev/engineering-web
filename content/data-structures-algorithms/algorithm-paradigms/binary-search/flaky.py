# A look that lies now and then: 10 looks, each answer wrong with a chance of 5 %.
import random
import sys; sys.path.insert(0, "build")
from step1 import first_yes
rnd = random.Random(1); LOOKS, LIE, TRIES = 10, .05, 20_000
class Stop(Exception): pass

def one(p, truth): return (p >= truth) != (rnd.random() < LIE)
def twice(p, truth):
    a, b = one(p, truth), one(p, truth)
    if a != b: raise Stop
    return a
def majority(p, truth): return sum(one(p, truth) for _ in range(3)) >= 2
print("                     right   wrong  stopped   right by formula")
for name, ask, good in (("one run per look", one, .95), ("two runs, must agree", twice, .95 ** 2),
                        ("majority of three", majority, .95 ** 3 + 3 * .95 ** 2 * .05)):
    good = good ** LOOKS
    right = wrong = stopped = 0
    for _ in range(TRIES):
        truth = rnd.randint(1, 2 ** LOOKS)
        try:
            if first_yes(0, 2 ** LOOKS, lambda p: ask(p, truth)) == truth: right += 1
            else: wrong += 1
        except Stop: stopped += 1
    print(f"{name:20} {right / TRIES:5.1%}  {wrong / TRIES:5.1%}  {stopped / TRIES:6.1%}   {good:.1%}")
    assert abs(right / TRIES - good) < .02
