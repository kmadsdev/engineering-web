"""Exercise 3: stale-while-revalidate."""
from step1 import PATH, Clock, hms, rules
from step2 import Origin as Step2Origin
from step3 import Cache as Step3

class Origin(Step2Origin):
    def get(self, path, headers):
        answer = super().get(path, headers)
        answer.headers["Cache-Control"] = "public, max-age=60, stale-while-revalidate=30"
        return answer

class Cache(Step3):
    waited = False                                  # did the last visitor wait for the origin?
    def lookup(self, path, headers):
        copy = self.copies.get(path)
        if copy:
            left = self.lifetime(copy[0]) - self.age(copy)
            if -rules(copy[0]).get("stale-while-revalidate", 0) < left <= 0:
                super().lookup(path, headers)       # a real cache does this in the background
                self.waited = False
                return copy                         # and this visitor gets the old one at once
            self.waited = left <= 0
        else:
            self.waited = True
        return super().lookup(path, headers)

if __name__ == "__main__":
    origin = Origin()
    edge = Cache(origin, "edge")
    noon = 12 * 3600
    for at in (-19, 0, 41, 42, 130, 230):
        Clock.now = noon + at
        if at == 0:
            origin.version, origin.price = 18, 5900
            continue
        body = edge.get(PATH).body
        print(hms(Clock.now), body[-5:-1], "waited 80 ms" if edge.waited else "at once")
