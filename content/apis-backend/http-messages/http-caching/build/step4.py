"""Step 4: who may keep it? A shared cache and a private one read the same words differently."""
from step1 import Answer, Clock, rules
from step3 import Cache as Step3

class Cache(Step3):
    def __init__(self, behind, name, shared):
        super().__init__(behind, name)
        self.shared = shared

    def may_keep(self, request, answer):
        say = rules(answer)
        if answer.status != 200 or "no-store" in say:
            return False
        if self.shared and "private" in say:
            return False
        if self.shared and "Authorization" in request:      # somebody is signed in
            return "public" in say or "s-maxage" in say or "must-revalidate" in say
        return True

    def lifetime(self, answer):
        say = rules(answer)
        if "no-cache" in say:
            return 0                                        # keep it, but ask every time
        if self.shared and "s-maxage" in say:
            return say["s-maxage"]
        return say.get("max-age", 0)

    def lookup(self, path, request):
        found = super().lookup(path, request)
        if not self.may_keep(request, found[0]):
            self.copies.pop(self.key(path, request), None)
        return found

class Pages:                                # an origin that sends one body with any rule
    def __init__(self, rule):
        self.rule, self.asked = rule, 0

    def get(self, path, request):
        self.asked += 1
        same = request.get("If-None-Match") == '"1"'
        head = {"ETag": '"1"', "Cache-Control": self.rule}
        return Answer(304, head) if same else Answer(200, head, "body")

def tries(rule, shared, request):           # two requests, 5 s apart: who had to answer the second one?
    origin = Pages(rule)
    cache = Cache(origin, "x", shared)
    cache.get("/x", request)
    kept = "/x" in cache.copies
    Clock.now += 5
    cache.get("/x", request)
    return "gone" if not kept else "asks" if origin.asked == 2 else "copy"

if __name__ == "__main__":
    print("%-32s %8s %6s %15s" % ("Cache-Control", "browser", "edge", "edge, signed in"))
    for rule in ("max-age=60", "public, max-age=60", "private, max-age=60", "private, no-cache",
                 "no-cache", "no-store", "public, max-age=0, s-maxage=60"):
        ways = tries(rule, False, {}), tries(rule, True, {}), tries(rule, True, {"Authorization": "Bearer brandt"})
        print("%-32s %8s %6s %15s" % ((rule,) + ways))
