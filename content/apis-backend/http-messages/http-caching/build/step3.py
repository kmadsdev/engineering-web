"""Step 3: the browser is a cache too. Every copy tells how old it already is."""
from step1 import PATH, Answer, Clock, hms
from step2 import Cache as Step2, Origin

class Cache(Step2):
    def __init__(self, behind, name):
        super().__init__(behind)
        self.name, self.trace = name, []

    def age(self, copy):                    # new: the age that it brought along counts
        answer, stored = copy
        return answer.headers.get("Age", 0) + Clock.now - stored

    def get(self, path, headers={}):
        had = self.copies.get(self.key(path, headers))
        copy = self.lookup(path, headers)
        answer = copy[0]
        word = "has it" if copy is had else "asks" if had else "empty"
        self.trace.append("%s %s" % (self.name, word))
        head = {**answer.headers, "Age": self.age(copy)}
        if headers.get("If-None-Match") == head["ETag"]:
            return Answer(304, head)        # new: a cache answers "still 17" itself
        return Answer(200, head, answer.body)

def shop():
    origin = Origin()
    edge = Cache(origin, "edge")
    return origin, edge, Cache(edge, "Samu"), Cache(edge, "Brandt")

def day(origin, edge, samu, brandt):
    noon = 12 * 3600
    for at, who in ((-80, brandt), (-19, brandt), (0, None), (10, samu), (30, samu), (41, brandt), (45, samu)):
        Clock.now = noon + at
        if who is None:
            origin.version, origin.price = 18, 5900
            print(hms(Clock.now), " the price is 59.00 now")
            continue
        for cache in (edge, samu, brandt):
            cache.trace.clear()
        origin.log.clear()
        answer = who.get(PATH)
        way = who.trace + edge.trace + ["shop says " + s for s in origin.log]
        left = who.lifetime(answer) - answer.headers["Age"]
        print("%s  %-6s reads %s  age %2d, %2d s left  %s" % (
            hms(Clock.now), who.name, answer.body[-5:-1], answer.headers["Age"], left, ", ".join(way)))

if __name__ == "__main__":
    day(*shop())
