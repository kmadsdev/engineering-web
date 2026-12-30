"""Step 5: two copies of one address (Vary), and the ways to throw a copy away."""
from step1 import PATH, Answer, Clock, hms
from step2 import Origin as Step2Origin
from step4 import Cache as Step4

class Cache(Step4):
    def __init__(self, behind, name, shared):
        super().__init__(behind, name, shared)
        self.vary = {}                      # path: names of the request headers that matter

    def key(self, path, request):           # new: a copy is found by its address and those headers
        return (path,) + tuple(request.get(name, "") for name in self.vary.get(path, []))

    def lookup(self, path, request):
        before = self.key(path, request)
        found = super().lookup(path, request)
        names = found[0].headers.get("Vary", "").split(",")
        self.vary[path] = [name.strip() for name in names if name.strip()]
        if before in self.copies and before != self.key(path, request):
            self.copies[self.key(path, request)] = self.copies.pop(before)
        return found

    def purge(self, path):                  # new: the radio call "take it down"
        for key in [k for k in self.copies if k[0] == path]:
            del self.copies[key]

    def put(self, path, price):             # new: a change that passes through throws the copies away
        answer = self.behind.put(path, price)
        if answer.status < 400:
            self.purge(path)
        return answer

class Origin(Step2Origin):
    def get(self, path, request):
        answer = super().get(path, request)
        answer.headers.update({"Cache-Control": "public, max-age=0, s-maxage=60", "Vary": "Accept-Language"})
        return answer

    def put(self, path, price):
        self.version, self.price = self.version + 1, price
        return Answer(200, {})

def look(who, language="en"):
    return who.get(PATH, {"Accept-Language": language}).body[-5:-1]

def world():
    origin = Origin()
    zurich, vienna = Cache(origin, "Zurich", True), Cache(origin, "Vienna", True)
    return zurich, vienna, Cache(zurich, "Samu", False), Cache(vienna, "Brandt", False)

if __name__ == "__main__":
    zurich, vienna, samu, brandt = world()
    Clock.now = 12 * 3600 - 19              # 11:59:41
    print("Samu", look(samu), " in German", look(samu, "de"), " Brandt", look(brandt))
    print("Zurich keeps copies for", sorted(key[1] for key in zurich.copies))
    Clock.now = 12 * 3600
    zurich.put(PATH, 5900)                  # the price tool sends its change through Zurich
    print(hms(Clock.now), "after the PUT    Samu", look(samu), " Brandt", look(brandt))
    vienna.purge(PATH)
    print(hms(Clock.now), "after the purge  Samu", look(samu), " Brandt", look(brandt))
