# Step 3: a truck drowns the call. Without a question both wait forever, with one Malik finds out.
# Run: python3 step3.py silent
#      python3 step3.py asks
import sys
from step1 import World
from step2 import CallingTop, Malik


class AskingMalik(Malik):
    """If there's room for 0, he asks after 12 seconds, and waits twice as long each time."""
    wait, alarm = 12, None

    def hears(self, landed, room):
        super().hears(landed, room)
        if room:
            self.wait, self.alarm = AskingMalik.wait, None
        elif self.sent < self.total:
            self.alarm = self.world.now + self.wait
            self.world.at(self.alarm, self.ask)

    def ask(self):
        if self.alarm != self.world.now:                # an old alarm: the board has opened since then
            return
        self.world.say(f'Malik: "Still nothing?"  (after {self.wait} s)')
        self.wait *= 2
        landed, room = self.top.landed, self.top.free()
        self.world.say(f'Oda: "{landed} here. Room for {room}!"')
        self.hears(landed, room)


if __name__ == "__main__":
    kind = {"silent": Malik, "asks": AskingMalik}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    if not kind:
        sys.exit("Say silent or asks.")
    world = World()
    top = CallingTop(world)
    top.lose = 1
    malik = kind(world, top)
    world.run()
    print(f"{top.used} of 60 in the wall" + ("" if top.used == 60 else f". Malik waits for a call, Oda for brick {malik.sent + 1}"))
    assert top.used == (60 if kind is AskingMalik else 35)
