# Step 2: Lotte asks again, first blindly, then after a look into the book. Run: python3 step2.py
import time
from step1 import SECOND, Gateway, Service, ask, depot

class LookService(Service):                                # new: which orders came from this slip?
    def do_GET(self):
        slip = self.path.partition("?reference=")[2]
        if not slip: return self.say(400, {"why": "no slip number"})
        self.say(200, {"orders": [o for o, s in self.server.store.book if s == slip]})
class LookGateway(Gateway):
    def do_GET(self): self.forward("GET")

def blind(port):
    status, _, body = ask(port)
    if status in (502, 504):
        time.sleep(5 * SECOND); status, _, body = ask(port)      # Lotte thinks for 5 s
    return status
def look_first(port):
    status, _, body = ask(port)
    if status in (502, 504):
        time.sleep(5 * SECOND)
        if ask(port, "GET", "/v1/orders?reference=slip-12")[2]["orders"]: return "found it"
        status, _, body = ask(port)
    return status

if __name__ == "__main__":
    results = {}
    for client in (blind, look_first):
        for day, takes in (("hangs up", 0), ("slow", 42)):
            store, port = depot(day, takes, LookService, LookGateway)
            last = client(port); time.sleep(takes * SECOND)
            results[client.__name__, day] = len(store.book)
            print(f"{client.__name__:11} {day:9} last answer {last!s:9} cupboards {len(store.book)}")
    assert results == {("blind", "hangs up"): 2, ("blind", "slow"): 2, ("look_first", "hangs up"): 1, ("look_first", "slow"): 2}
