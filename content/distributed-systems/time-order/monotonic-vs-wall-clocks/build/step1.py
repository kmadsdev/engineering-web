# Step 1: one counter, and a tower clock that a keeper can set. All times in ms, a minute of the bakery is 100.
class Machine:
    def __init__(self, wall=0, mono=0):
        self.truth = 0.0                  # what an outsider with a perfect watch would say
        self.count = float(mono)          # the counter. Nobody can set it
        self.base = wall - mono           # what has to be added to get the time of day
        self.speed = 1.0
    def run(self, ms):                    # time goes by
        self.truth += ms
        self.count += ms * self.speed
    def wall(self): return self.count + self.base
    def step(self, ms): self.base += ms   # the keeper turns the hand

def wait(m, clock, limit, events=()):     # wait until `clock` has gone on by `limit`
    events, start, begin = dict(events), m.truth, clock()
    end = begin + limit
    while clock() < end - 1e-6:
        m.run(0.5)
        due = events.pop(m.truth - start, None)
        if due: due()
    return m.truth - start, clock() - begin

if __name__ == "__main__":
    for turn in (0, -1300, +1300):
        m = Machine()
        true, shown = wait(m, m.wall, 4500, {3000: lambda: m.step(turn)})
        print(f"hand turned by {turn:+6,} ms   the tower says {shown:6,.0f} ms   in truth {true:6,.0f} ms")
