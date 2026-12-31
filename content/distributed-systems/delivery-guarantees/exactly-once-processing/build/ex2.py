# Exercise 2: the sum is in the shelter's database, the place in the broker. No transaction covers both.
from step1 import coins

def run(trust, crash_after):
    shelter, broker, runs = {"sum": 0, "place": 0}, {"place": 0}, 0
    while broker["place"] < 1000:
        place = broker["place"] if trust == "broker" else shelter["place"]
        for start in range(place, 1000, 100):
            shelter = {"sum": shelter["sum"] + sum(coins[start:start + 100]), "place": start + 100}    # one transaction
            if start + 100 == crash_after and runs == 0:
                break                                # the crash, before the broker hears of it
            broker["place"] = start + 100
        runs += 1
        if runs > 2:
            break
    return shelter["sum"] - sum(coins[:1000]), broker["place"]

for trust in ("broker", "shelter"):
    for crash_after in (400, 1000):
        off, place = run(trust, crash_after)
        print(f"after a crash at {crash_after:5,} trust the {trust:7}: sum off by {off / 100:+7.2f}, the broker's place is {place:,}")
