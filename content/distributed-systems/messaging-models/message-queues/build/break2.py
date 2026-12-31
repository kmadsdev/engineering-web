# Break it, 2: the deadline is shorter than the work, 150 ms for a job of 200.
from step2 import run
from step4 import TimedRack

class ShortRack(TimedRack):
    DEADLINE = 0.150

if __name__ == "__main__":
    run(["7001"], 0.6, ShortRack)
