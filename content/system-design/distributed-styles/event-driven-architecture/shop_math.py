# The sums of this page. Run: python3 shop_math.py compare | sizes | slow | catchup | nine | loop
import json, sys

RATE, MONTH = 46, 30_000_000                                   # orders a second on the strong evening, orders in 30 days
STAY = {"own work": 20, "stock": 20, "payment": 160, "commit": 5}                     # ms, checkout waits for these
READERS = {"receipts": 190, "warehouse": 60, "loyalty": 30, "analytics": 20, "bestsellers": 10}      # ms of work per order
GOOD = 0.999                                                   # share of its calls that each service answers
AWAY, PARTITIONS, COPIES, DAY = 40 * 60, 16, 3, 1_000_000        # s the warehouse is away, parts and copies of the log, orders a day

event = {"specversion": "1.0", "type": "shop.mare.OrderPlaced", "source": "/mare/checkout", "id": "9310442",
         "time": "2026-12-16T20:14:03.2Z", "data": {"order": 8412907, "customer": 88213, "total_cents": 7900,
         "currency": "EUR", "lines": [[31007, 1, 4900], [88, 2, 1500]]}}
pack = lambda e: json.dumps(e, separators=(",", ":")).encode()

def compare():
    stay, five = sum(STAY.values()), sum(READERS.values())
    print(f"{'':<34}{'five calls':>12}{'one event':>12}")
    print(f"{'answer to the customer, ms':<34}{stay + five:>12}{stay:>12}")
    print(f"{'services that have to answer':<34}{2 + len(READERS):>12}{2:>12}")
    print(f"{'orders that work, %':<34}{100 * GOOD ** 7:>12.3f}{100 * GOOD ** 2:>12.3f}")
    print(f"{'orders that fail in 30 days':<34}{MONTH * (1 - GOOD ** 7):>12,.0f}{MONTH * (1 - GOOD ** 2):>12,.0f}")
    print(f"{'a sixth reader: checkout changes':<34}{'yes':>12}{'no':>12}")
    assert stay == 205 and five == 310

def sizes():
    note = {**{k: v for k, v in event.items() if k != "data"}, "subject": "8412907"}      # the only field about the order
    kinds = ["OrderPlaced", "PaymentTaken", "ParcelPacked", "ParcelSent", "ParcelDelivered"]
    print(f"notification, only the fact      {len(pack(note)):>5} B, and {RATE * len(READERS)} questions a second come back to checkout")
    print(f"the order travels in the event   {len(pack(event)):>5} B, no question")
    print(f"the whole life of one order      {len(kinds):>5} events, and all of them are kept for good")
    print(f"a day of events                  {DAY * len(pack(event)) / 1e6:>5.0f} MB, seven days {7 * DAY * len(pack(event)) / 1e9:.2f} GB, in {COPIES} copies {COPIES * 7 * DAY * len(pack(event)) / 1e9:.2f}")
    assert len(pack(event)) == 240, len(pack(event))

def slow():
    relay, hop = 25, 1                                         # ms until the relay looks again (mean), ms to the broker or a reader
    stored = sum(STAY.values()) + relay + hop
    print(f"{0:>12,} ms  the customer clicks")
    print(f"{sum(STAY.values()):>12,} ms  order and event are committed, the customer has her answer")
    print(f"{stored:>12,} ms  the relay has carried the event to the broker")
    late_by = lambda name: AWAY * 1000 if name == "warehouse" else 0
    for name, ms in sorted(READERS.items(), key=lambda r: r[1] + late_by(r[0])):
        late = late_by(name)                                   # after 40 minutes the event has long been in the log
        print(f"{(late or stored) + hop + ms:>12,} ms  {name} is done" + (", after 40 minutes away" if late else ""))

def shares(threads):                                           # 16 parts on 3 threads: 6, 5, 5
    return [PARTITIONS // threads + (i < PARTITIONS % threads) for i in range(threads)]

def drain(threads):
    """The busiest thread decides: what arrives for it, what it can do, seconds until it has caught up (None: never)."""
    arrive, able = RATE * max(shares(threads)) / PARTITIONS, 1000 / READERS["warehouse"]
    return arrive, able, AWAY / (able / arrive - 1) if able > arrive else None

def waiting(threads, minutes):                                 # events that wait, so long after the warehouse stopped
    total = 0
    for parts in shares(threads):
        arrive = RATE * parts / PARTITIONS
        back = max(0, minutes * 60 - AWAY)
        total += max(0, arrive * min(minutes * 60, AWAY) + (arrive - 1000 / READERS["warehouse"]) * back)
    return total

def catchup():
    line = AWAY * RATE
    print(f"waiting after 40 minutes: {line:,} events = {line * len(pack(event)) / 1e6:.1f} MB, {line // PARTITIONS:,} in each part")
    print("threads  parts of the busiest  arrive for it  it can do  caught up after")
    for threads in (3, 4, 5, 8):
        arrive, able, seconds = drain(threads)
        print(f"{threads:>7}  {max(shares(threads)):>20}  {arrive:>11.2f}/s  {able:>7.2f}/s  " + (f"{seconds / 60:.0f} min" if seconds else "never"))
    assert round(waiting(4, 40)) == line and waiting(4, 130) == 0
    print(f"3 threads, three hours after the stop: {waiting(3, 180):,.0f} events still wait")

def nine():                                                    # the worst case: an event is deleted as early as it may be
    for log, mark, start in ((7, 7, "end"), (7, 7, "oldest"), (7, 30, "end"), (14, 7, "end"), (14, 14, "end")):
        away = 9
        on_tape, known = min(away, log), away <= mark
        found = known and away <= log                          # the bookmark is there, and so is the event it points to
        lost = 0 if found else (away if start == "end" else away - on_tape)
        print(f"log {log:>2} days, bookmark {mark:>2} days, else start at the {start:<7}: {lost} days = {lost * DAY:>9,} orders never read" + (", at worst" if start == "oldest" or lost and known else ""))

def loop():
    for limit in (16, None):
        seconds = 3600
        if limit:
            print(f"with a limit of {limit} hops: {RATE} orders a second make {RATE * limit} events a second, for good")
        else:
            running = RATE * seconds                           # each order starts a circle that never ends
            print(f"without one: after an hour {running:,} circles turn. At 11 ms a hop they want {running / 0.011 / 1e6:.0f} million events a second")

if __name__ == "__main__":
    globals()[sys.argv[1]]()
