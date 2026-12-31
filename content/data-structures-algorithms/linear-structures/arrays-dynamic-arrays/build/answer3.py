from step1 import SIZE, load, store
from step2 import Array, allocate

ROOM = 8                                     # places per room, never more

class Rooms:
    def __init__(self):
        self.doors, self.length = Array(), 0         # an array with the address of each room

    def address(self, seat):
        if not 0 <= seat < self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        return self.doors.get(seat // ROOM) + SIZE * (seat % ROOM)

    def append(self, value):
        if self.length == ROOM * self.doors.length:
            self.doors.append(allocate(ROOM))        # one more room, nobody moves
        store(self.doors.get(self.length // ROOM) + SIZE * (self.length % ROOM), value)
        self.length += 1

choir = Rooms()
for number in range(16):
    choir.append(100 + number)
note = choir.address(12)
for number in range(16, 100):
    choir.append(100 + number)
print("seat 12 then and now:", note, choir.address(12), "- value", load(note))
print("copied elements: 0, copied addresses of rooms:", choir.doors.copied)
assert [load(choir.address(seat)) for seat in range(100)] == list(range(100, 200))
