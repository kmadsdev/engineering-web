# What one question to another module costs. Run: python3 call_cost.py
import http.client, subprocess, sys, time

LEFT = {"key rack": 5}
def inside(item):                       # behind the door
    return LEFT[item]
def slot(item):                         # the public function of the module
    return inside(item)
def careful_slot(item):                 # the same, and it looks at what comes in
    if not isinstance(item, str) or item not in LEFT:
        raise ValueError(item)
    return inside(item)

SERVER = """
from http.server import BaseHTTPRequestHandler, HTTPServer
class Stock(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Length", "1"); self.end_headers(); self.wfile.write(b"5")
    def log_message(self, *any): pass
s = HTTPServer(("127.0.0.1", 0), Stock); print(s.server_port, flush=True); s.serve_forever()
"""

def per_call(ways, rounds=15):
    """{name: nanoseconds}: all ways take turns, and the fastest of 15 rounds counts"""
    best = {name: float("inf") for name in ways}
    for _ in range(rounds):
        for name, (work, n) in ways.items():
            start = time.perf_counter_ns()
            for _ in range(n):
                work("key rack")
            best[name] = min(best[name], (time.perf_counter_ns() - start) / n)
    return list(best.items())

house = subprocess.Popen([sys.executable, "-c", SERVER], stdout=subprocess.PIPE, text=True)
try:
    line = http.client.HTTPConnection("127.0.0.1", int(house.stdout.readline()))
    def street(item):
        line.request("GET", "/left"); return int(line.getresponse().read())
    results = per_call({"directly": (inside, 200_000), "through the slot": (slot, 200_000), "slot that checks its input": (careful_slot, 200_000),
                        "another process, HTTP, same machine": (street, 1_000)})
finally:
    house.kill(); house.wait()
for name, ns in results:
    print(f"{name:36}{ns:10,.0f} ns")
slot_ns, street_ns = results[1][1], results[3][1]
print(f"the slot adds {slot_ns - results[0][1]:.0f} ns, the street is {street_ns / slot_ns:,.0f} times as long as the slot")
assert results[0][1] < slot_ns < results[2][1] and street_ns > 100 * results[2][1]
