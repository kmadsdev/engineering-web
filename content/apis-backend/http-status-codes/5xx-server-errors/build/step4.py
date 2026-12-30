# Step 4: the same slow day with five settings of the time limits. Run: python3 step4.py
import threading, time
from step1 import SECOND, Gateway, Service, Store, ask, depot

NEVER = 1000
class TooSlow(Exception): pass
class LimitedStore(Store):                                 # the database: stops the WORK, and nothing is written
    limit, busy = 5, 42                                    # the search takes 42 s today
    def write(self, slip):
        time.sleep(min(self.limit, self.busy) * SECOND)
        if self.limit < self.busy: raise TooSlow("nothing written")
        return super().write(slip)
class LimitedService(Service):                             # the service: stops WAITING for the database
    limit = 10
    def do_POST(self):
        self.read(); result = []
        def work():
            try: result.append((201, {"id": self.server.store.write("slip-12")}))
            except TooSlow as why: result.append((503, {"why": str(why)}))
        t = threading.Thread(target=work, daemon=True); t.start(); t.join(self.limit * SECOND)
        self.say(*(result[0] if result else (503, {"why": "database silent, outcome unknown"})))

def run(store, service, gateway, client):
    kinds = [type(k.__name__, (k,), {name: limit}) for k, name, limit in
             ((LimitedStore, "limit", store), (LimitedService, "limit", service), (Gateway, "patience", gateway))]
    book, port = depot(store=kinds[0], service=kinds[1], gateway=kinds[2])
    t = time.monotonic(); status, author, body = ask(port, patience=client); t = (time.monotonic() - t) / SECOND
    time.sleep(max(0, 50 - t) * SECOND)
    return status, author, t, len(book.book), body.get("why", "")

if __name__ == "__main__":
    print("store service gateway client   Lotte gets        after   orders at 50 s")
    seen = []
    for limits in ((5, 10, 30, 60), (NEVER, 10, 30, 60), (NEVER, NEVER, 30, 60), (NEVER, NEVER, NEVER, 60), (5, 10, 30, 4)):
        status, author, t, orders, why = run(*limits); seen.append((status, author, orders))
        due = min(42, *limits); assert due - 0.5 < t < due + 12    # who gave up first, or Ole's 42 s
        cells = [str(x) if x < NEVER else "-" for x in limits]
        print(f"{cells[0]:>5} {cells[1]:>7} {cells[2]:>7} {cells[3]:>6}   {status or '---'} by {author:8} {due:>5} s   {orders}   {why}")
    assert seen == [(503, "service", 0), (503, "service", 1), (504, "gateway", 1), (201, "service", 1), (None, "nobody", 0)]
