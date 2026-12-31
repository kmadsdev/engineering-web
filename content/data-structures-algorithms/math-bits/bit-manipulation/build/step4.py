# Step 4: a million members. Cards against lists of numbers
import random, sys
MEMBERS = 1_000_000

def club():
    rnd = random.Random(59)
    everybody = range(MEMBERS)
    lists = {"active": rnd.sample(everybody, 400_000),
             "brazil": rnd.sample(everybody, 50_000),
             "paused": rnd.sample(everybody, 1_000)}
    cards = {}
    for name, members in lists.items():
        row = bytearray(MEMBERS // 8)
        for m in members:
            row[m // 8] |= 1 << m % 8          # byte m // 8, place m % 8
        cards[name] = int.from_bytes(row, "little")
    return lists, cards

def by_card(c):
    return bin(c["active"] & c["brazil"] & ~c["paused"]).count("1")

def by_list(l):
    active, paused = set(l["active"]), set(l["paused"])
    return sum(1 for m in l["brazil"] if m in active and m not in paused)

if __name__ == "__main__":
    lists, cards = club()
    for name in lists:
        print(f"{name:7} list {4 * len(lists[name]):9,} bytes   card {MEMBERS // 8:7,} bytes")
    print("found", by_card(cards), "by card,", by_list(lists), "by list")
    assert by_card(cards) == by_list(lists)
