"""Step 2: a server that fails, and two layers against it: a time limit and retries."""

class Failed(Exception):
    """No page this time. Another try may help."""


class CutOff(BaseException):
    """A limit has ended this call. The layers inside that limit don't handle it, they pass it on."""


class World:
    """Clock, server and notes. Time is only a number, so waiting a second costs nothing."""
    def __init__(self):
        self.now, self.alarms, self.plan = 0, [], []
        self.calls, self.asked, self.notes = 0, 0, []

    def wait(self, ms):
        first = min(self.alarms, key=lambda alarm: alarm[0], default=None)
        if first and first[0] < self.now + ms:
            self.now = first[0]
            raise CutOff(first)
        self.now += ms

    def server(self, ticket, path):
        self.calls += 1
        ms, works = self.plan.pop(0) if self.plan else (200, True)
        self.wait(ms)
        if not works:
            raise Failed("error 503")
        return f"page of {path}"


def limit(inner, world, ms=1000):
    def layer(ticket, path):
        alarm = [world.now + ms]
        world.alarms.append(alarm)
        try:
            return inner(ticket, path)
        except CutOff as cut:
            if cut.args[0] is alarm:     # mine: from here on it's an ordinary failure
                raise Failed(f"no answer within {ms} ms") from None
            raise                        # it belongs to a limit further out
        finally:
            world.alarms.pop()
    return layer


def retry(inner, world, tries=3, pause=200):
    def layer(ticket, path):
        for left in range(tries - 1, -1, -1):
            try:
                return inner(ticket, path)
            except Failed:
                if not left:
                    raise
                world.wait(pause)
    return layer


ERROR, SILENCE, FINE = (100, False), (60_000, True), (200, True)     # ms until the answer, and does it work


def play(call, world, ticket="gaspar", path="/today"):
    start = world.now
    try:
        result = call(ticket, path)
    except Exception as error:
        result = str(error)
    return result, world.now - start


if __name__ == "__main__":
    for name, build in (("retry around limit", lambda w: retry(limit(w.server, w), w)),
                        ("limit around retry", lambda w: limit(retry(w.server, w), w))):
        print(name)
        for silent in range(4):
            world = World()
            world.plan = [SILENCE] * silent
            result, ms = play(build(world), world)
            print(f"  {silent} silent, then fine: {ms:5} ms  {result}")
        world = World()
        world.plan = [ERROR, SILENCE, FINE]
        result, ms = play(build(world), world)
        print(f"  error, silent, fine: {ms:5} ms  {result}")
