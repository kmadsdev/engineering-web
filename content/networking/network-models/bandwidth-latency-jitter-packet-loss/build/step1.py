# Step 1: a road with a narrow bridge. Two vans leave the farm at the same moment.
# Run: python3 step1.py


class Road:
    def __init__(self, gap, travel):
        self.gap = gap              # minutes that one van needs for the bridge: the width
        self.travel = travel        # minutes for the rest of the way: the length
        self.free = 0               # when the bridge is free again

    def send(self, now):
        start = max(now, self.free)             # somebody may still be on the bridge
        self.free = start + self.gap
        return self.free + self.travel          # the arrival at the market


def clock(minutes):
    return f"{(6 + int(minutes) // 60) % 24:02}:{int(minutes) % 60:02}"     # minute 0 is six in the morning


if __name__ == "__main__":
    road = Road(gap=6, travel=354)
    for van in (1, 2):
        print(f"van {van} leaves at {clock(0)} and arrives at {clock(road.send(0))}")
    wide = Road(gap=0.6, travel=354)
    print(f"with a bridge ten times as wide, van 1 arrives at {clock(wide.send(0))}")
