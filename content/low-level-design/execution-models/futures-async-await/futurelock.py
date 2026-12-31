# Oxide's futurelock, rebuilt by hand: a job is first in line for the key, and nobody lets it go on.
# Run: python3 futurelock.py
import types


@types.coroutine
def pause():
    yield


class Lock:                              # fair: the key is put into the hand of whoever has waited longest
    def __init__(self):
        self.holder, self.line = None, []

    async def take(self, who):
        self.line.append(who)
        self.hand_over()
        while self.holder != who:
            await pause()

    def give_back(self):
        self.holder = None
        self.hand_over()

    def hand_over(self):
        if self.holder is None and self.line:
            self.holder = self.line.pop(0)


async def use(lock, who):
    await lock.take(who)
    print(f"  {who} has the key and gives it back")
    lock.give_back()


def drive(job):                          # lets a job go on for one step: True when it's finished
    try:
        job.send(None)
        return False
    except StopIteration:
        return True


def evening(own_driver):
    lock = Lock()
    lock.line.append("somebody else")
    lock.hand_over()                     # the key is out when the story begins
    bundle = use(lock, "the bundle")
    drive(bundle)                        # one step: now it stands in line
    check = use(lock, "the check")       # the alarm rings: before going on, look something up, with the same key
    drive(check)
    lock.give_back()                     # the key comes back, and goes to the first in line
    for turn in range(1000):
        if own_driver and bundle and drive(bundle):
            bundle = None
        if drive(check):
            print(f"  all done after turn {turn + 1}")
            return
    print(f"  after 1,000 turns: the key belongs to {lock.holder}, in line: {lock.line}")
    bundle.close()
    check.close()


print("one task drives only the check:")
evening(False)
print("the bundle has a driver of its own:")
evening(True)
