# Step 4: the tower. A brick needs a minute to the top, and a note needs a minute down. Nobody phones.
# Run: python3 step4.py
from step1 import World
from step2 import CallingTop, Malik

UP = DOWN = 60                                          # seconds


class TowerMalik(Malik):
    speed = 1                                           # bricks a second

    def belt(self):
        while self.sent < min(self.edge, self.total) and self.world.now >= self.next:
            for _ in range(min(self.speed, self.edge - self.sent)):
                self.sent += 1
                self.world.at(self.world.now + UP, self.top.brick)
            self.next = self.world.now + 1
            self.world.at(self.next, self.belt)

    def hears(self, landed, room):
        self.world.at(self.world.now + DOWN, self.reads, landed + room)

    def reads(self, edge):
        self.edge = max(self.edge, edge)
        self.world.at(max(self.world.now, self.next), self.belt)


class Tower(CallingTop):
    def brick(self):
        self.landed += 1
        assert self.landed - self.used <= self.room     # nothing ever falls down
        self.eskil()                                    # he takes it at once, and a note goes down


def pace(room, speed):
    """Bricks per second in ten round trips, after the first two."""
    world = World()
    top = Tower(world, room, armful=1, phone=None)
    malik = TowerMalik(world, top, total=10_000)
    malik.speed = speed
    seen = []
    for minute in (4, 24):
        world.at(minute * 60, lambda: seen.append(top.used))
    world.at(24 * 60, world.todo.clear)
    world.run()
    return (seen[1] - seen[0]) / (20 * 60)


if __name__ == "__main__":
    print("board   belt     arrives   of the belt")
    for room, speed in ((30, 1), (60, 1), (120, 1), (240, 1), (30, 2), (240, 2)):
        got = pace(room, speed)
        assert abs(got - min(speed, room / (UP + DOWN))) < 0.005
        print(f"{room:4}   {speed}/s   {got:6.2f}/s   {got / speed:9.0%}")
