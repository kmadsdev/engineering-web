# Python's own event loop on a clock that's only a number: nobody waits, the clock jumps to the next alarm.
import asyncio
import selectors


class Jump(selectors.DefaultSelector):
    now = 0.0

    def select(self, timeout=None):
        if timeout is None:                          # no alarm is set and nothing is ready
            raise RuntimeError("nobody can go on")
        self.now += max(0, timeout)
        return super().select(0)


class NumberClock(asyncio.SelectorEventLoop):
    def __init__(self):
        self.jump = Jump()
        super().__init__(self.jump)

    def time(self):
        return round(self.jump.now, 6)


def run(main):
    loop = NumberClock()
    try:
        return loop.run_until_complete(main)
    finally:
        loop.close()


def ms():
    return round(asyncio.get_running_loop().time() * 1000)
