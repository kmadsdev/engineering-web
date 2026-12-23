# Step 5: a server dies. Run: python3 step5.py memory   or   python3 step5.py shared
import sys
from step1 import Shop, click, serve
from step3 import Balancer, start
from step4 import SharedShop, room

class CarefulBalancer(Balancer):
    def do_GET(self):
        while True:
            try:
                return super().do_GET()
            except ConnectionRefusedError:      # nobody opened, so nothing was done: safe to ask the next one
                print("       balancer: no answer, next server")
    do_POST = do_GET

if __name__ == "__main__":
    room()
    fleet = CarefulBalancer.fleet = start(SharedShop if sys.argv[1:] == ["shared"] else Shop, 3)
    port = serve(CarefulBalancer)
    click(port, "GET", "/cart", "otto")
    print("before", *click(port, "POST", "/cart/towel", "ines"))
    fleet[1][2].kill()                          # server-2 is gone, with everything in its memory
    fleet[1][2].join()
    for n in range(4):
        print("after ", *click(port, "GET", "/cart", "ines"))
