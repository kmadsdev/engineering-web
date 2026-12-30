"""Break it, part 2: cache deception and cache poisoning, and what each cure does."""
from step1 import Answer, Clock
from step5 import Cache

class ByEnding(Cache):                      # an edge rule: a .jpg is kept for 60 s, whatever the origin says
    def lookup(self, path, request):
        self.path = path
        return super().lookup(path, request)
    def may_keep(self, request, answer):
        return answer.status == 200 and self.path.endswith(".jpg")
    def lifetime(self, answer):
        return 60

class Compares(ByEnding):                   # cure: the content has to be what the ending promises
    def may_keep(self, request, answer):
        return super().may_keep(request, answer) and answer.headers["Content-Type"] == "image/jpeg"

class Orders:                               # generous: ignores what follows /v1/me/orders
    def __init__(self, strict=False):
        self.strict = strict
    def get(self, path, request):
        head = {"ETag": '"1"', "Cache-Control": "private, no-cache", "Content-Type": "application/json"}
        if self.strict and path != "/v1/me/orders":
            return Answer(404, head, "not found")
        if "Authorization" not in request:
            return Answer(401, head, "who are you?")
        return Answer(200, head, "orders of " + request["Authorization"])

class Page:                                 # builds a link from a header that anybody can send
    def __init__(self, vary):
        self.vary = vary
    def get(self, path, request):
        host = request.get("X-Forwarded-Host", "shop.example")
        return Answer(200, {"ETag": '"%s"' % host, "Cache-Control": "public, max-age=60", "Vary": self.vary},
                      "script from " + host)

class Strips(Cache):                        # cure: the edge throws the header away
    def lookup(self, path, request):
        return super().lookup(path, {k: v for k, v in request.items() if k != "X-Forwarded-Host"})

def deception(edge, origin):                # Mrs. Brandt opens the link, then the attacker does, without a token
    wall, link = edge(origin, "edge", True), "/v1/me/orders/x.jpg"
    wall.get(link, {"Authorization": "Brandt"})
    Clock.now += 5
    return wall.get(link).body

def poisoning(edge, origin):                # the attacker asks first, then Samu with a normal request
    wall = edge(origin, "edge", True)
    wall.get("/", {"X-Forwarded-Host": "evil.example"})
    Clock.now += 5
    return wall.get("/").body

if __name__ == "__main__":
    print("deception: what the attacker gets")
    for name, edge, origin, safe in (("edge keeps every .jpg", ByEnding, Orders(), False),
                                     ("edge obeys private", Cache, Orders(), True),
                                     ("origin says 404", ByEnding, Orders(strict=True), True),
                                     ("edge compares Content-Type", Compares, Orders(), True)):
        got = deception(edge, origin)
        print("  %-28s %s" % (name, got))
        assert ("Brandt" not in got) == safe
    print("poisoning: what Samu gets")
    for name, edge, origin, safe in (("header not in the key", Cache, Page(""), False),
                                     ("edge throws it away", Strips, Page(""), True),
                                     ("header in the key (Vary)", Cache, Page("X-Forwarded-Host"), True)):
        got = poisoning(edge, origin)
        print("  %-28s %s" % (name, got))
        assert ("evil" not in got) == safe
