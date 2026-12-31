# Step 1: a belt, a board with 30 places, and nobody who calls. One brick a second goes up, 60 in all.
# Run: python3 step1.py
import heapq

ROOM, TOTAL, ARMFUL = 30, 60, 5          # places on the board, bricks for the wall, what Eskil picks up at once
PHONE = (5, 305)                         # his call: from 0:05 to 5:05


class World:
    """A clock, and a list of things that will happen. No real waiting."""
    def __init__(self):
        self.now, self.todo, self.count = 0, [], 0

    def at(self, when, do, *args):
        self.count += 1
        heapq.heappush(self.todo, (when, self.count, do, args))

    def run(self):
        while self.todo:
            self.now, _, do, args = heapq.heappop(self.todo)
            do(*args)

    def say(self, text):
        print(f"{self.now // 60}:{self.now % 60:02}  {text}")


class Top:
    """The board, and Eskil who empties it."""
    def __init__(self, world, room=ROOM, armful=ARMFUL, phone=PHONE):
        self.world, self.room, self.armful, self.phone = world, room, armful, phone
        self.landed = self.used = self.fell = 0
        if phone:
            world.at(phone[1], self.eskil)              # he hangs up and looks at the board

    def free(self):
        return self.room - (self.landed - self.used)

    def brick(self):
        if self.free() == 0:
            self.fell += 1
            return
        self.landed += 1
        self.eskil()

    def eskil(self):
        busy = self.phone and self.phone[0] < self.world.now < self.phone[1]
        lying = self.landed - self.used
        if not busy and lying >= self.armful:
            self.used += lying                          # he takes everything that lies there
            self.taken(lying)

    def taken(self, bricks):
        pass                                            # step 2 calls down from here


if __name__ == "__main__":
    world = World()
    top = Top(world)
    for second in range(1, TOTAL + 1):
        world.at(second, top.brick)
    world.run()
    world.say(f"{TOTAL} bricks sent, {top.used} in the wall, {top.fell} fell down")
    assert (top.used, top.fell) == (35, 25)
