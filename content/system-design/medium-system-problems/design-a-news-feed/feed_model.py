# Praça's feed in numbers. Run: python3 feed_model.py loads | read | score | seen | cost
import math, sys
DAY = 86_400
people, opens, posts = 50e6, 500e6, 10e6                 # per day
awake, factor = 200, 2.94                                # followers who have a tray, peak / average
entry, length = 16, 800                                  # bytes, notes per tray
opens_peak = 17_000

# One opening of the feed: (step, kind, what the clock shows in ms, CPU in ms)
READ = [("phone to the front door", "trip", 11.5, 0),
        ("front door to a feed server", "trip", 0.6, 0),
        ("wait for a free core", "queue", 1.92, 0),
        ("collect: tray, own lists, seen, suggestions", "trip", 4.0, 0),
        ("filter 1,200 numbers", "work", 0.2, 0.2),
        ("small model, 560 posts x 2 us", "work", 1.12, 1.12),
        ("signals for 200 posts", "trip", 0.25, 0),
        ("large model, 200 posts x 0.1 ms", "work", 5.0, 20.0),
        ("fill in 20 posts", "trip", 0.58, 0),
        ("last look and building the answer", "work", 3.5, 3.5),
        ("40 KB through 50 Mbit/s", "transfer", 6.4, 0),
        ("front door to the phone", "trip", 11.5, 0)]

def machines(cpu_ms):                                    # 4 cores each, 60 % busy with 2 of 3 zones left, equal zones
    return 3 * math.ceil(opens_peak * cpu_ms / 1000 / 0.6 * 1.5 / 4 / 3)

def memory_machines(gb): return 2 * math.ceil(gb / 24)   # 32 GB each, 24 of them filled, two copies

def bloom(n, p=0.01): return -n * math.log(p) / math.log(2) ** 2 / 8      # bytes

def transfer(gb):                                        # dollars for sending, tiers of 10, 40, 100 TB of 1,024 GB
    bill = 0
    for size, price in ((10_240, .09), (40_960, .085), (102_400, .07), (1e12, .05)):
        bill += min(gb, size) * price; gb -= min(gb, size)
    return bill

def seen_bytes(): return 3 * bloom(2_000, 1 / 300)          # three filters of ten days each, 200 posts a day

def score(like, comment, hours): return (like + 4 * comment) * 0.5 ** (hours / 12)

def loads():
    per_s = posts / DAY
    print(f"posts            {per_s:9,.0f}/s on average {per_s * factor:9,.0f}/s in the evening")
    print(f"feed opens       {opens / DAY:9,.0f}/s            {opens_peak:9,.0f}/s")
    print(f"notes into trays {per_s * awake:9,.0f}/s            {per_s * factor * awake:9,.0f}/s")
    print(f"new notes for one person a day: {posts * awake / people:.0f}, places in 10 feeds of 20 posts: 200")
    print(f"a full tray: {entry * length / 1000} KB, it reaches back {length / (posts * awake / people):.0f} days")
    print(f"all trays: {people * entry * length / 1e9:,.0f} GB")
    left = 100_000 - per_s * factor * awake
    print(f"one post for 20 M trays, with {left:,.0f} notes/s to spare: {20e6 / left:,.0f} s")
    assert posts * awake / people == 40 and entry * length == 12_800

def read():
    t = 0
    print("  at ms   lasts  CPU ms  step")
    for name, kind, ms, cpu in READ:
        t += ms
        print(f"{t:7.2f} {ms:7.2f} {cpu:7.2f}  {name} ({kind})")
    inside = sum(r[2] for r in READ[1:10]); cpu = sum(r[3] for r in READ)
    print(f"in the servers {inside:.2f} ms, CPU {cpu:.2f} ms, machines {machines(cpu)}, before ranking {machines(5)}")
    assert abs(t - 46.57) < 1e-6 and machines(5) == 54 and 200 * 0.1 / 4 == 5.0

def scores():
    for name, like, comment, hours in [("Bia's news, 3 hours old", .30, .10, 3), ("Ana's photo, 4 seconds old", .35, .05, 0),
                                       ("Lua's photo, 2 seconds old", .20, .01, 0), ("Bia's joke, 2 days old", .60, .10, 48)]:
        print(f"{score(like, comment, hours):.3f}  {name}: ({like:.2f} + 4 x {comment:.2f}) x 0.5^({hours}/12)")

def seen():
    print("per person  all people  new posts hidden  what is kept")
    for name, size, filters, wrong in (("4,000 plain IDs", 32_000, 0, 0), ("1 filter for 4,000", bloom(4_000), 1, 0.01),
                                       ("2 filters for 2,000 each", 2 * bloom(2_000), 2, 0.01),
                                       ("3 filters for 2,000 each, more exact", seen_bytes(), 3, 1 / 300)):
        print(f"{size:8,.0f} B  {size * people / 1e9:7,.0f} GB  {100 * (1 - (1 - wrong) ** filters):14.2f} %  {name}")
    assert round(bloom(2_000, 1 / 300)) == 2_968

def costs():
    vm, mem, hours = 0.192, 0.252, 730
    cpu = sum(r[3] for r in READ)
    parts = {"pictures, 480 KB per open at $0.02 per GB": opens * 365 / 12 * 480e3 / 1e9 * 0.02,
             "transfer of the answers": transfer(opens * 365 / 12 * 40e3 / 1e9),
             "machines that ranking adds": (machines(cpu) - machines(5)) * vm * hours,
             "trays, two copies": memory_machines(people * entry * length / 1e9) * mem * hours,
             "machines for the rest of an open": machines(5) * vm * hours,
             "seen filters, two copies": memory_machines(seen_bytes() * people / 1e9) * mem * hours,
             "cache for the posts of 14 days": memory_machines(14 * posts * 2e3 / 1e9) * mem * hours,
             "posts of one year on disks": 3_504,
             "fan-out workers, 6 machines": 6 * vm * hours}
    assert list(parts.values()) == sorted(parts.values(), reverse=True)
    assert round(transfer(608_333)) == 34_308 and round(transfer(608_333 * .35)) == 14_537
    return parts

def cost():
    parts, cpu = costs(), sum(r[3] for r in READ)
    for name, d in parts.items(): print(f"${d:9,.0f}  {name}")
    total = sum(parts.values())
    print(f"${total:9,.0f}  a month = {total * 12 / people * 100:.1f} cents per person and year")
    print(f"without pictures ${total - parts['pictures, 480 KB per open at $0.02 per GB']:,.0f}")
    print(f"machines: {machines(5)} + {machines(cpu) - machines(5)} for ranking, {memory_machines(640)} for trays")

if __name__ == "__main__":
    {"loads": loads, "read": read, "score": scores, "seen": seen, "cost": cost}[sys.argv[1]]()
