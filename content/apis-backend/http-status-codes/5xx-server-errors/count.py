# The same six minutes, counted by the client, the gateway and the service. Real sockets, 100 orders a minute. Run: python3 count.py
# This gateway never tries a second instance. One that does, such as NGINX, would repair minute 3 by itself.
import os, sys, threading, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import SECOND, Gateway, Service, Store, ask, start

FATES = {2: ("slow", 20), 3: ("refused", 17), 4: ("full", 25), 5: ("lost", 10)}   # minute: what happens, to how many of 100
seen = {who: {m: [0, 0] for m in range(1, 7)} for who in ("client", "gateway", "service")}
lock = threading.Lock()
def note(who, minute, status):
    with lock: seen[who][minute][0] += 1; seen[who][minute][1] += status is None or status >= 500

class CountingService(Service):
    def do_POST(self):
        minute, fate = self.path.strip("/").split("/"); self.server.day = "full" if fate == "full" else "fine"
        n = int(self.headers["Content-Length"]); self.rfile.read(n)
        if fate == "full": self.say(503, {"why": "no free place"}, {"Retry-After": "7200"})
        else:
            if fate == "slow": time.sleep(42 * SECOND)
            with lock: book.append(fate)
            self.say(201, {})
    def say(self, status, *rest): note(self.who, int(self.path.split("/")[1]), status); super().say(status, *rest)
    who = "service"
class CountingGateway(Gateway):
    def forward(self, method, body=None):
        self.told = None
        self.server = type("S", (), {"back": closed if "refused" in self.path else back}); super().forward(method, body)
        note("gateway", int(self.path.split("/")[1]), self.told)
    def send_response_only(self, code, message=None): self.told = code; super().send_response_only(code, message)

book = []
dead, closed = start(Service); dead.shutdown(); dead.server_close()        # a port on which nobody listens
_, back = start(CountingService); _, front = start(CountingGateway)
def order(minute, fate):
    try: status = ask(closed if fate == "lost" else front, path=f"/{minute}/{fate}")[0]
    except OSError: status = None                           # no connection to the gateway at all
    note("client", minute, status)

for minute in range(1, 7):
    fate, n = FATES.get(minute, ("fine", 0))
    threads = [threading.Thread(target=order, args=(minute, fate if i < n else "fine")) for i in range(100)]
    for t in threads: t.start(); time.sleep(0.002)
    for t in threads: t.join()
time.sleep(15 * SECOND)                                     # Ole's last orders
print("minute   what happens        client   gateway   service")
names = {"slow": "20 wait 42 s", "refused": "17 find no one", "full": "25 are sent away", "lost": "10 never arrive"}
for m in range(1, 7):
    print(f"{m:6}   {names.get(FATES.get(m, ('',))[0], 'all is well'):16}" + "".join(f"{seen[w][m][1]:5}/{seen[w][m][0]}".rjust(10) for w in seen))
total = {w: [sum(seen[w][m][i] for m in range(2, 6)) for i in (1, 0)] for w in seen}
print("bad four minutes:", ", ".join(f"{w} {a}/{b} = {a / b:.1%}" for w, (a, b) in total.items()))
print("orders made although the client got an error:", book.count("slow"))
bad = 23 * 240
print(f"at 23 orders/s: {bad:,} orders in four minutes, {bad * total['client'][0] / 400:,.0f} errors, {bad * book.count('slow') / 400:,.0f} of them were made")
assert total == {"client": [72, 400], "gateway": [62, 390], "service": [25, 373]}
