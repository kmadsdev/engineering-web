"""Step 2: when the time is up, ask "still number 17?" instead of fetching everything again."""
from step1 import PATH, Answer, Clock, hms, rules

class Origin:
    def __init__(self):
        self.version, self.price, self.log = 17, 6500, []

    def get(self, path, headers):
        tag = '"%d"' % self.version
        head = {"ETag": tag, "Cache-Control": "public, max-age=60"}
        if headers.get("If-None-Match") == tag:
            self.log.append("304")
            return Answer(304, head)        # "yes, still 17": headers only
        self.log.append("200")
        return Answer(200, head, '{"sku":"TEAPOT-03","unit_price":%d}' % self.price)

class Cache:
    def __init__(self, behind):
        self.behind, self.copies = behind, {}

    def age(self, copy):
        answer, stored = copy
        return Clock.now - stored

    def lifetime(self, answer):
        return rules(answer).get("max-age", 0)

    def key(self, path, headers):
        return path

    def lookup(self, path, headers):
        key = self.key(path, headers)
        copy = self.copies.get(key)
        if copy and self.age(copy) < self.lifetime(copy[0]):
            return copy
        headers = {name: value for name, value in headers.items() if name != "If-None-Match"}
        if copy:                            # our own question, not that of whoever asked us
            headers["If-None-Match"] = copy[0].headers["ETag"]
        answer = self.behind.get(path, headers)
        if answer.status == 304:            # the old body, the new headers, a new hour
            answer = Answer(200, {**copy[0].headers, **answer.headers}, copy[0].body)
        self.copies[key] = (answer, Clock.now)
        return self.copies[key]

    def get(self, path, headers={}):
        return self.lookup(path, headers)[0]

if __name__ == "__main__":
    origin = Origin()
    wall = Cache(origin)
    for wait, what in ((0, "first visitor"), (61, "copy is 61 s old"), (19, "price changes to 59.00"),
                       (41, "copy is 60 s old")):
        Clock.now += wait
        if "price" in what:
            origin.version, origin.price = 18, 5900
        body = wall.get(PATH).body
        print("%s  %-23s %s  shop said so far: %s" % (hms(Clock.now), what, body, " ".join(origin.log)))
