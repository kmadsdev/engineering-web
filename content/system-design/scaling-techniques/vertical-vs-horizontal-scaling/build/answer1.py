# Exercise 1: each visitor always goes to the same server. Run: python3 answer1.py
import zlib
from step1 import Shop, click, ines, reply, serve
from step3 import Balancer, start

def home(visitor, servers):                     # the same name always gives the same number
    return zlib.crc32(visitor.encode()) % servers

class StickyBalancer(Balancer):
    def do_GET(self):
        visitor = self.headers["Cookie"].split("=")[1]
        name, port, _ = self.fleet[home(visitor, len(self.fleet))]
        reply(self, *click(port, self.command, self.path, visitor))
    do_POST = do_GET

if __name__ == "__main__":
    StickyBalancer.fleet = start(Shop, 3)
    ines(serve(StickyBalancer))
    crowd = [f"visitor-{n}" for n in range(9000)]
    print("carts per server:", [sum(home(v, 3) == s for v in crowd) for s in range(3)])
    moved = sum(home(v, 3) != home(v, 4) for v in crowd)
    print(f"a fourth server: {moved} of 9000 visitors now go to another server than before")
