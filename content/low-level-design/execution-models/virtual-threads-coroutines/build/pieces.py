# Answer 1: Bruno reads his 240 minutes in pieces of 5. Run: python3 pieces.py
from step2 import Room, reader


def polite(room, name, minutes, piece):
    while minutes > 0:
        room.read(min(piece, minutes))
        minutes -= piece
        yield 0                                 # to the back of the line
    print("%3d  %-7s is done" % (room.now, name))


room = Room()
room.start(reader(room, "Adaeze", 5))
room.start(polite(room, "Bruno", 240, 5))
room.start(reader(room, "Chiara", 5))
room.run()
