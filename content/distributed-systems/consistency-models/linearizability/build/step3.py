# Step 3: three copies, and nobody in charge. Change two of three, ask two of three.
import heapq
import random
import sys
from step2 import Op, check, show, smallest


class Signs:
    """Three copies and a network. A client is a generator that yields a message for all three."""
    def __init__(self, delay):
        self.copies = [(1, "", "open") for _ in range(3)]    # version, who wrote it, value
        self.delay, self.now, self.queue, self.n = delay, 0.0, [], 0
        self.history, self.log = [], []

    def at(self, time, todo):
        self.n += 1
        heapq.heappush(self.queue, (time, self.n, todo))

    def note(self, text):
        self.log.append(f"{self.now:5.1f} ms  {text}")

    def start(self, time, who, client, then=None):
        self.at(time, lambda: self.go(who, client, None, then))

    def go(self, who, client, answers, then):
        try:
            message = client.send(answers)
        except StopIteration:
            return then and then(self.now)
        got = []

        def arrive(i):
            if message[0] == "store" and message[1] > self.copies[i]:   # only something newer
                self.copies[i] = message[1]
                self.note(f"copy {i + 1} now shows {message[1][2]}, version {message[1][0]} (from {who})")
            answer = self.copies[i]
            self.at(self.now + self.delay(who, i, True), lambda: receive(answer))

        def receive(answer):
            got.append(answer)
            if len(got) == 2:                                # two of three are enough
                self.go(who, client, got, then)

        for i in range(3):
            self.at(self.now + self.delay(who, i, False), lambda i=i: arrive(i))

    def write(self, who, value):
        start = self.now
        self.note(f"{who} wants {value}")
        newest = max((yield ("ask",)))                       # which version is the newest?
        yield ("store", (newest[0] + 1, who, value))
        self.done(who, start, "write", value)

    def read(self, who):
        start = self.now
        newest = max((yield ("ask",)))
        yield from self.before_answer(who, newest)
        self.done(who, start, "read", newest[2])

    def before_answer(self, who, newest):                    # step 4 puts something here
        yield from ()

    def done(self, who, start, what, value):
        self.history.append(Op(who, round(start, 1), round(self.now, 1), what, value))
        self.note(f"{who}'s {what} is done: {value}")

    def run(self):
        while self.queue:
            self.now, _, todo = heapq.heappop(self.queue)
            todo()
        return self.history


#              copy: 1    2    3      milliseconds, one way
DISTANCE = {"Reto":  [0.3, 0.3, 0.3],
            "Carla": [0.3, 0.3, 0.5],
            "Yann":  [0.5, 0.3, 0.3]}
SLOW = {("Reto", 1): 1.6, ("Reto", 2): 2.0}                  # two of his messages are held up


def story(kind):
    """Reto alone changes the sign, so he knows the next version and needn't ask for it."""
    signs = kind(lambda who, i, back: DISTANCE[who][i] if back else SLOW.get((who, i), DISTANCE[who][i]))

    def close():
        signs.note("Reto wants closed")
        yield ("store", (2, "Reto", "closed"))
        signs.done("Reto", 0.0, "write", "closed")

    call = lambda now: signs.start(now + 0.1, "Yann", signs.read("Yann"))   # her call takes 0.1 ms
    signs.start(0.0, "Reto", close())
    signs.start(0.4, "Carla", signs.read("Carla"), then=call)
    signs.run()
    return signs


def afternoon(kind, seed):
    """Reto and Selma change the sign, Carla and Yann look four times each. Delays by lot."""
    lot = random.Random(seed)
    signs = kind(lambda who, i, back: 0.3 + lot.expovariate(1 / 0.1) + (5 if lot.random() < 0.1 else 0))

    def day(who, values):                                    # one thing after the other
        def next_one(now):
            if values:
                value = values.pop(0)
                client = signs.write(who, value) if value else signs.read(who)
                signs.start(now + lot.uniform(0, 3), who, client, next_one)
        next_one(0.0)
    day("Reto", ["closed", "icy"])
    day("Selma", ["groomed", "windy"])
    day("Carla", [None] * 4)
    day("Yann", [None] * 4)
    return signs.run()


def many(kind, runs=2000):
    bad = [seed for seed in range(runs) if check(afternoon(kind, seed))[0] is None]
    print(f"{runs:,} afternoons: {len(bad)} that one single sign can't explain")
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["many"]:
        bad = many(Signs)
        seed = min(bad, key=lambda seed: len(smallest(afternoon(Signs, seed))))
        print(f"The shortest contradiction is in afternoon {seed}:")
        show(smallest(afternoon(Signs, seed)))
    else:
        signs = story(Signs)
        print("\n".join(signs.log))
        print("One order that fits." if check(signs.history)[0] else "NO ORDER FITS.")
