"""Step 1: a cache that believes what the sheet says about itself."""
PATH = "/v1/products/TEAPOT-03"

class Clock:                                # we turn it by hand, so every run is the same
    now = 11 * 3600 + 58 * 60 + 40          # 11:58:40 in seconds

def hms(t):
    return "%d:%02d:%02d" % (t // 3600, t // 60 % 60, t % 60)

class Answer:
    def __init__(self, status, headers, body=""):
        self.status, self.headers, self.body = status, headers, body

def rules(answer):                          # "public, max-age=60" becomes {"public": True, "max-age": 60}
    found = {}
    for word in answer.headers.get("Cache-Control", "").lower().split(","):
        name, _, value = word.strip().partition("=")
        if name:
            found[name] = int(value) if value.isdigit() else True
    return found

class Origin:                               # the shop's own server: Dr. Moen
    asked = 0
    def get(self, path, headers):
        self.asked += 1
        return Answer(200, {"Cache-Control": "public, max-age=60"}, '{"sku":"TEAPOT-03","unit_price":6500}')

class Cache:                                # the wall of the hut
    def __init__(self, behind):
        self.behind, self.copies = behind, {}

    def get(self, path, headers={}):
        if path in self.copies:
            answer, stored = self.copies[path]
            if Clock.now - stored < rules(answer).get("max-age", 0):
                return answer               # still good: nobody else hears of this request
        answer = self.behind.get(path, headers)
        self.copies[path] = (answer, Clock.now)
        return answer

if __name__ == "__main__":
    origin = Origin()
    wall = Cache(origin)
    print(hms(Clock.now), wall.get(PATH).body)
    for hiker in range(40):
        Clock.now += 1
        wall.get(PATH)
    print(hms(Clock.now), "41 requests, the shop heard", origin.asked)
    Clock.now += 21
    wall.get(PATH)
    print(hms(Clock.now), "42 requests, the shop heard", origin.asked)
