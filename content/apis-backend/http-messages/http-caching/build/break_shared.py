"""Break it: a rule "keep everything for 60 s" at the edge, against an attack or a slow evening."""
from step1 import Answer, Clock
from step5 import Cache

class Careless(Cache):                      # the wall that pins up every message
    def may_keep(self, request, answer):
        return answer.status == 200
    def lifetime(self, answer):
        return 60

class Orders:                               # answers each customer with their own page, if they show their token
    def get(self, path, request):
        who = request.get("Authorization")
        if who is None or ("customers" in path and who not in path):
            return Answer(403, {"ETag": '"0"', "Cache-Control": "no-store"}, "not yours")
        return Answer(200, {"ETag": '"%s-1"' % who, "Cache-Control": "private, no-cache"}, "orders of " + who)

def leak(kind, path_of):
    edge = kind(Orders(), "edge", True)
    brandt = edge.get(path_of("Brandt"), {"Authorization": "Brandt"}).body
    Clock.now += 5
    samu = edge.get(path_of("Samu"), {"Authorization": "Samu"}).body
    guess = edge.get(path_of("Brandt"), {"Authorization": "Samu"}).body
    return samu, guess

if __name__ == "__main__":
    one, own = lambda who: "/v1/me/orders", lambda who: "/v1/customers/%s/orders" % who
    for name, kind, path_of in (("rules obeyed, /me/orders", Cache, one),
                                ("keep everything, /me/orders", Careless, one),
                                ("keep everything, /customers/NAME", Careless, own)):
        samu, guess = leak(kind, path_of)
        print("%-34s Samu gets: %-18s Samu at Brandt's address: %s" % (name, samu, guess))
    assert leak(Cache, own) == ("orders of Samu", "not yours")
