# Exercise 1: a bell every 20 ms that doesn't drift. Run: python3 ex1.py
from step2 import TimerLoop


class Bells(TimerLoop):
    def every(self, period, job):
        if not period > 0:
            raise ValueError("a period is longer than 0 seconds")
        first = self.now()

        def ring(number):
            try:
                job()
            finally:                                           # also after a job that has failed
                passed = int((self.now() - first) / period)   # bells that were due while a callback blocked
                number = max(number, passed) + 1               # are left out, not rung one after the other
                if not entry.stopped:
                    entry.next = self.later(max(0, first + number * period - self.now()), ring, number)

        class Handle:
            stopped = False

            def cancel(self):                                  # also from inside the job
                self.stopped = True
                self.next.cancel()

        entry = Handle()
        entry.next = self.later(period, ring, 1)
        return entry


if __name__ == "__main__":
    loop = Bells()
    loop.clock, rang = 0, []
    loop.now = lambda: loop.clock                              # a clock that we turn by hand, in ms

    def sleep(pause):
        loop.clock += pause or 0
    loop.sleep = sleep

    def job():
        rang.append(loop.clock)
        loop.clock += 50 if len(rang) == 3 else 1              # the third job blocks for 50 ms
        if len(rang) == 6:
            bell.cancel()
    bell = loop.every(20, job)
    loop.run()
    print("rang at", rang)
    assert rang == [20, 40, 60, 120, 140, 160]
