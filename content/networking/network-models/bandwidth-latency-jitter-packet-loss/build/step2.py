# Step 2: a lane in front of the bridge. It has an end, and a van that finds it full is gone.
# Run: python3 step2.py
import random
from step1 import Road


class Lane(Road):
    def __init__(self, gap, travel, room, loss=0.0, seed=4):
        super().__init__(gap, travel)
        self.room, self.loss, self.dice = room, loss, random.Random(seed)

    def send(self, now, size=1.0):              # size 1 is a van, 0.01 a motorbike
        wait = max(0.0, self.free - now)
        if wait > self.room * self.gap:         # the lane is full
            return None
        self.free = now + wait + self.gap * size
        if self.dice.random() < self.loss:      # an accident behind the bridge
            return None
        return self.free + self.travel


if __name__ == "__main__":
    for room in (80, 10):
        lane = Lane(6, 354, room)
        arrivals = [lane.send(minute) for minute in range(0, 1200, 5)]      # a van every 5 minutes, for 20 hours
        there = [a - minute for minute, a in zip(range(0, 1200, 5), arrivals) if a]
        print(f"lane for {room} vans: {len(arrivals)} left, {arrivals.count(None):2} lost, "
              f"on the way {min(there) / 60:.1f} to {max(there) / 60:.1f} hours")
