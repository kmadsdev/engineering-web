# Answers to the exercises. Run: python3 answers.py friday | alarm | replay | cleared
import sys
from step2 import Reader, publish, read, says

def friday():
    arrive, away = 116, 40 * 60
    for threads in (6, 8, 16):
        speed = threads / 0.060
        if speed <= arrive:
            print(f"{threads:>2} threads: {speed:.0f}/s against {arrive}/s, never")
        else:
            print(f"{threads:>2} threads: {speed:.0f}/s against {arrive}/s, {away / (speed / arrive - 1) / 60:.0f} min")

def alarm():
    done = {}
    def note(name):
        return lambda event: done.setdefault(name, set()).add(event["data"]["order"])
    crew = [Reader(name, "", note(name)) for name in ("receipts", "warehouse", "loyalty")]
    def evening(kind, orders, awake):
        for order in orders:
            publish(kind, order)
        for reader in awake:
            reader.run()
        end = len(read(0))
        for reader in crew:
            behind, worked = end - reader.bookmark(), len(set(orders) & done.get(reader.name, set()))
            verdict = "ASLEEP" if behind else "MISSES TODAY'S ORDERS" if worked < len(orders) else "fine"
            print(f"   {reader.name:<11}behind {behind}   done of today's {len(orders)}: {worked}   {verdict}")
    print("loyalty is asleep:")
    evening("OrderPlaced", range(1, 4), crew[:2])
    print("loyalty is back, and the event has a new name:")
    evening("OrderConfirmed", range(4, 7), crew)

def replay():
    points = {"loyalty": 0, "loyalty-2": 0}
    def add(name, rule):
        def work(event):
            points[name] += rule(event["data"]["cents"])
        return work
    old = Reader("loyalty", "Customers", add("loyalty", lambda cents: cents // 100))
    for order, cents in ((8412907, 7900), (8412908, 2500), (8412909, 12000)):
        publish("OrderPlaced", order, cents=cents)
        old.run()
    new = Reader("loyalty-2", "Customers", add("loyalty-2", lambda cents: cents // 100 * (2 if cents >= 5000 else 1)))
    print("before:", points, "the new reader's bookmark:", new.bookmark())
    new.run()
    print("after: ", points, "both at", old.bookmark(), new.bookmark())

def cleared():
    def check(event):
        order = event["data"]["order"]
        if event["data"]["cents"] > 50000:
            print("   fraud       holds", order, "for a person")
        else:
            publish("OrderCleared", order)
    fraud = Reader("fraud", "Payments", check)
    warehouse = Reader("warehouse", "Logistics", says("warehouse", "packs"), wants=("OrderCleared",))
    for order, cents in ((8412907, 7900), (8412908, 90000), (8412909, 2500)):
        publish("OrderPlaced", order, cents=cents)
    fraud.run()
    warehouse.run()

if __name__ == "__main__":
    globals()[sys.argv[1]]()
