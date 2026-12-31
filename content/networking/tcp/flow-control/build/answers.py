# The answers of the exercises. Run: python3 answers.py 1     (or 2, 3, 4)
import sys
from step1 import ARMFUL, TOTAL, World
from step2 import CallingTop
from step3 import AskingMalik


def one():
    """The phone call lasts an hour, and the call after it is lost."""
    world = World()
    top = CallingTop(world, phone=(5, 3605))
    top.lose = 1
    AskingMalik(world, top)
    world.say = lambda text: print(f"{world.now} s  {text}") if world.now >= 3000 else None
    world.run()
    assert top.used == TOTAL


def two():
    """10 Gbit/s, 20 ms: how large must the window be, and which shift does it need?"""
    window = 10e9 * 0.020 / 8 * 1448 / 1538
    shift = next(s for s in range(15) if 65_535 << s >= window)
    print(f"{window / 1e6:.1f} MB, shift {shift}: up to {(65_535 << shift) / 1e6:.1f} MB. Shift {shift - 1} ends at {(65_535 << shift - 1) / 1e6:.1f} MB")


class PatientTop(CallingTop):
    """After the pause Eskil takes one armful every five seconds, and Oda calls after each."""
    def eskil(self):
        busy = self.phone[0] < self.world.now < self.phone[1]
        if not busy and self.landed - self.used >= ARMFUL and self.world.now >= getattr(self, "again", 0):
            self.used += ARMFUL
            self.again = self.world.now + 5
            self.world.at(self.again, self.eskil)
            if self.world.now >= self.phone[1] and self.lose:
                self.lose -= 1
                self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"  (lost)')
            else:
                if self.landed == 35:
                    self.world.say(f'Oda: "{self.landed} here. Room for {self.free()}!"')
                self.call()


def three():
    """He empties the board in armfuls. How many calls must get lost until only a question helps?"""
    for lost in (1, 5, 6):
        print(f"{lost} lost:")
        world = World()
        top = PatientTop(world)
        top.lose = lost
        AskingMalik(world, top)
        say = world.say
        world.say = lambda text: say(text) if world.now >= 305 else None
        world.run()


def four():
    """10,000 phones that read slowly. What may lie in the proxy?"""
    for name, each in (("128 KiB per connection", 128 << 10), ("32 MiB per connection", 32 << 20)):
        print(f"{name}: {10_000 * each / 1e9:.1f} GB")
    print(f"24 GiB for all TCP buffers are {(24 << 30) // (32 << 20)} full buffers of 32 MiB")


if __name__ == "__main__":
    answer = {"1": one, "2": two, "3": three, "4": four}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    if not answer:
        sys.exit("Say 1, 2, 3 or 4.")
    answer()
