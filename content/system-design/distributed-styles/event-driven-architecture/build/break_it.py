# Break it: python3 break_it.py silent | renamed | loop
import os, sys
from step2 import Reader, publish, read, readers, says
from step4 import the_map

def silent():
    """One order a day. loyalty stops after day 1, and nobody looks. On day 10 it's started again, the way Kafka does it."""
    loyalty = Reader("loyalty", "Customers", says("loyalty", "adds points for"))
    publish("OrderPlaced", 8412901)
    loyalty.run()
    for order in range(8412902, 8412911):
        publish("OrderPlaced", order)
    print("   day 10, before the start:")
    the_map()
    os.remove(loyalty.file)                # the broker has forgotten the bookmark after 7 days
    print("   the broker has forgotten the bookmark:")
    the_map()
    loyalty.move(len(read(0)))             # no bookmark: begin at the end
    loyalty.run()
    print("   loyalty has been started again:")
    the_map()

def renamed():
    """Someone finds a better word."""
    publish("OrderPlaced", 8412907)
    publish("OrderConfirmed", 8412908)
    for reader in readers:
        reader.run()
    the_map()

def loop(limit):
    """loyalty and the customer card tell each other about every change."""
    def answer(kind):
        def work(event):
            hops = event["data"].get("hops", 0) + 1
            if limit and hops > limit:
                print(f"   stopped: {event['id']} has made {hops - 1} hops")
            else:
                order = event["data"]["order"]
                publish(kind, order, id=f"{kind}-{order}-{hops}", hops=hops)
        return work
    loyalty = Reader("loyalty", "Customers", answer("PointsChanged"), wants=("OrderPlaced", "CardChanged"))
    card = Reader("card", "Customers", answer("CardChanged"), wants=("PointsChanged",))
    publish("OrderPlaced", 8412907)
    for round_ in range(500):
        loyalty.run()
        card.run()
    print(f"   one order, {limit or 'no'} limit, 500 rounds: {len(read(0)) - 1} events more on the tape")

if __name__ == "__main__":
    what = sys.argv[1]
    loop(int(sys.argv[2])) if what == "loop" else {"silent": silent, "renamed": renamed}[what]()
