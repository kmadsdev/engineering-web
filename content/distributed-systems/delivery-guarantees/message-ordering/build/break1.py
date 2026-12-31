# Break it: a third pile comes while slips are still waiting. Say how: now or drain.
import sys, threading, time
from step1 import TICK, Shop, run, work
from step2 import deal

BEFORE = [(7003, "created"), (7005, "created"), (7001, "paid")]        # still unread on the old pile
AFTER = [(7001, "canceled")]                                           # written after the change

def new_pile(name, pile, shop, wait_for):
    for thread in wait_for:                                            # drain: the old piles come first
        thread.join()
    work(name, pile, shop)

if __name__ == "__main__":
    drain = {"now": False, "drain": True}[sys.argv[1]]
    print("7001 % 2 =", 7001 % 2, "  7001 % 3 =", 7001 % 3)
    shop, old, new = Shop(), deal(BEFORE, 2), deal(AFTER, 3)
    cyril = threading.Thread(target=work, args=("Cyril", old[1], shop))
    cyril.start()
    time.sleep(5 * TICK)                               # five minutes later the customer cancels
    run([(new_pile, "Joris", new[2], shop, [cyril] if drain else [])])
    cyril.join()
    print("order 7001 ends as:", shop.status[7001])
    assert shop.status[7001] == ("canceled" if drain else "paid")
