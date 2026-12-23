# Step 3: three small servers and a balancer. Each server is a process with its own memory. Run: python3 step3.py
import itertools, multiprocessing, time
from http.server import BaseHTTPRequestHandler
from step1 import Shop, click, ines, reply, serve

def server(shop, name, pipe):                   # runs in a process of its own
    shop.name = name
    pipe.send(serve(shop))                      # tells the balancer its port
    time.sleep(60)

def start(shop, count):                         # returns [(name, port, process), ...]
    fleet = []
    for n in range(1, count + 1):
        here, there = multiprocessing.Pipe()
        process = multiprocessing.Process(target=server, args=(shop, f"server-{n}", there), daemon=True)
        process.start()
        fleet.append((f"server-{n}", here.recv(), process))
    return fleet

class Balancer(BaseHTTPRequestHandler):         # the person at the bus stop
    fleet, turn = [], itertools.count()

    def do_GET(self):
        name, port, _ = self.fleet[next(self.turn) % len(self.fleet)]      # round robin: 1, 2, 3, 1, ...
        visitor = self.headers["Cookie"].split("=")[1]
        reply(self, *click(port, self.command, self.path, visitor))
    do_POST = do_GET

    def log_message(self, *words):
        pass

if __name__ == "__main__":
    Balancer.fleet = start(Shop, 3)
    port = serve(Balancer)
    click(port, "GET", "/cart", "otto")         # somebody was here before Ines and got server-1
    ines(port)
