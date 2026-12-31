# Step 2: somebody calls. Oda says how many bricks have landed and how many more fit, and Malik stops there.
# Run: python3 step2.py
from step1 import ARMFUL, TOTAL, World, Top


class CallingTop(Top):
    """Oda minds the board: after every change she calls down two numbers."""
    malik, lose = None, 0                               # lose: how many calls after a pause drown in noise

    def brick(self):
        super().brick()
        self.call()
        if self.free() == 0:
            self.world.say(f'Oda: "{self.landed} here. Room for 0!"')

    def taken(self, bricks):
        if bricks > ARMFUL:                             # print only the big one after the pause
            self.world.say(f"Eskil takes {bricks}")
        if bricks == self.room and self.lose:           # the board was full, and now it's empty
            self.lose -= 1
            self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"  (a truck: nobody hears it)')
        else:
            self.call()

    def call(self):
        self.malik.hears(self.landed, self.free())


class Malik:
    """Sends one brick a second, up to the edge = bricks that have landed + room."""
    def __init__(self, world, top, total=TOTAL):
        self.world, self.top, self.total = world, top, total
        self.sent, self.edge, self.next = 0, top.room, 1   # next: when the belt takes another brick
        top.malik = self
        world.at(1, self.belt)

    def belt(self):
        if self.sent < min(self.edge, self.total) and self.world.now >= self.next:
            self.sent, self.next = self.sent + 1, self.world.now + 1
            self.world.at(self.next, self.belt)
            self.top.brick()
            if self.sent == self.total:
                self.world.say(f"the last of {self.total} bricks is up")

    def hears(self, landed, room):
        self.edge = landed + room
        self.world.at(max(self.world.now, self.next), self.belt)


if __name__ == "__main__":
    world = World()
    top = CallingTop(world)
    Malik(world, top)
    world.run()
    print(f"{top.used} in the wall, {top.fell} fell down")
    assert (top.used, top.fell, world.now) == (60, 0, 330)
