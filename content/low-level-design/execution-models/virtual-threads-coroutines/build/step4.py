# Step 4: the same room for Python's own async functions.
# Run: python3 step4.py
from step2 import Room


class Cellar:                                   # something that can be awaited
    def __init__(self, minutes):
        self.minutes = minutes

    def __await__(self):
        yield self.minutes                      # goes through every await above it, up to the room
        return "the book"


async def fetch(title):                         # a function between the reader and the wait
    book = await Cellar(20)
    return book + " " + title


async def reader(room, name):
    room.read(5)
    book = await fetch("on bridges")
    print("%3d  %s has %s" % (room.now, name, book))


def steps(coroutine):                           # Room calls next(), a coroutine wants send(None)
    while True:
        try:
            yield coroutine.send(None)
        except StopIteration:
            return


if __name__ == "__main__":
    room = Room()
    room.start(steps(reader(room, "Adaeze")))
    room.start(steps(reader(room, "Bruno")))
    room.run()
