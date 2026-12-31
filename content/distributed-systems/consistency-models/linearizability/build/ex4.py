# Exercise 4: Carla tells Yann the version number too, and he asks until he sees at least that one.
from step2 import check
from step3 import DISTANCE, SLOW, Signs


def read(signs, who, at_least, seen):
    start = signs.now
    newest = max((yield ("ask",)))
    while newest[0] < at_least:
        newest = max((yield ("ask",)))
    seen.append(newest[0])
    signs.done(who, start, "read", newest[2])


def story(token):
    signs = Signs(lambda who, i, back: DISTANCE[who][i] if back else SLOW.get((who, i), DISTANCE[who][i]))
    seen = []

    def close():
        yield ("store", (2, "Reto", "closed"))
        signs.done("Reto", 0.0, "write", "closed")
    call = lambda now: signs.start(now + 0.1, "Yann", read(signs, "Yann", seen[0] if token else 0, seen))
    signs.start(0.0, "Reto", close())
    signs.start(0.4, "Carla", read(signs, "Carla", 0, seen), then=call)
    return signs.run()


for token in (False, True):
    history = story(token)
    yann = [op for op in history if op.who == "Yann"][0]
    print("with the number:   " if token else "without the number:", f"Yann reads {yann.value} at {yann.end} ms.",
          "One order fits." if check(history)[0] else "NO ORDER FITS.")
