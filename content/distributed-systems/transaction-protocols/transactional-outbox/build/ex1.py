# Exercise 1: the broker is away for a while. The shop must not notice, and nothing may change places.
from step2 import new_world, place_order, relay
import step2

def careful_relay(shop, broker, tries):
    try:
        return relay(shop, broker)
    except ConnectionError:                     # stop at the first failure: whoever goes on changes the order
        return min(2 ** tries, 30)              # seconds until the next try: 1, 2, 4 ... at most 30

if __name__ == "__main__":
    shop, broker = new_world("outage")
    really_send, away = step2.send, True
    def send(broker, number, what):
        if away:
            raise ConnectionError
        really_send(broker, number, what)
    step2.send = send
    for minute in range(3):
        place_order(shop, 7001 + minute)
        print(f"order {7001 + minute} is saved. The relay waits {careful_relay(shop, broker, minute)} s")
    print("waiting in the outbox:", shop.execute("SELECT count(*) FROM outbox").fetchone()[0])
    away = False
    careful_relay(shop, broker, 0)
    print("the broker is back:", [n for (n,) in broker.execute("SELECT number FROM messages")])
