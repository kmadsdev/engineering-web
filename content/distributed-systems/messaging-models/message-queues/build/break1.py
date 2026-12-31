# Break it, 1: the slip is thrown away when the work begins, not when it ends.
from step2 import run
from step3 import kill_a
from step4 import TimedRack

class HastyRack(TimedRack):
    def take(self, worker):
        slip = super().take(worker)
        if slip:
            super().done(slip)
        return slip

    def done(self, slip):
        return True                                   # it's gone already

if __name__ == "__main__":
    run(["7001", "7002"], 1.15, HastyRack, kill_a)
