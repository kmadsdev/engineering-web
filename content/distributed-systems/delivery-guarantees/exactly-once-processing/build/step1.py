# Step 1: a table full of coins, a sum and a place. The phone rings between the two notes.
import random

coins = random.Random(108797).choices([10, 20, 50, 100], [25, 20, 25, 30], k=10_000)    # in cents

def count(disk, order, phone=None):
    total, place = disk["sum"], disk["place"]        # after a crash, the disk is all that's left
    while place < len(coins):
        total += coins[place]
        place += 1
        for name in order:                           # two notes, one after the other
            disk[name] = total if name == "sum" else place
            if place == phone and name == order[0]:
                return                               # the crash: the second note is never written

def money(cents):
    return f"{cents / 100:,.2f}"

if __name__ == "__main__":
    for order in (["sum", "place"], ["place", "sum"]):
        disk = {"sum": 0, "place": 0}
        count(disk, order, phone=4310)
        print(f"{order[0]} first. Crash, and the disk says: {disk['place']:,} coins, {money(disk['sum'])}")
        count(disk, order)
        off = disk["sum"] - sum(coins)
        print(f"   at the end {money(disk['sum'])}, right is {money(sum(coins))}: off by {off / 100:+.2f}")
