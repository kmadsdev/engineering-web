# The sums of the page. Run: python3 boxes.py slow | store | redis | disk
import sys

RATE, SIZE, NIGHT = 116, 1000, 2 * 3600        # messages a second, bytes each, seconds that search is away
SPEED = 3 * RATE                               # what search does in a second once it's back
WAY, WRITE = 0.5, 2.0                          # ms: one way through the network, writing into the boxes
WORK = {"stock": 5, "billing": 10, "fraud": 25, "email": 40}

def clock(seconds):
    return f"{int(seconds) // 3600}:{int(seconds) // 60 % 60:02}:{int(seconds) % 60:02}"

def slow():
    copies = {"stock": 1, "billing": 2, "fraud": 5, "email": 8}
    assert all(round(RATE * WORK[n] / 1000 / copies[n], 9) == 0.58 for n in WORK)     # each service is busy 58 % of the time
    paid = 3600                                                    # order 7001 is paid an hour after search stops
    ahead = RATE * paid
    print(f"{clock(0)}  search stops")
    print(f"{clock(paid)}  order 7001 is paid, order.paid is sent once. Ahead of it in search's box: {ahead:,}")
    stored = WAY + WRITE
    print(f"      + {stored:4.1f} ms  it lies in five boxes")
    print(f"      + {stored + WAY:4.1f} ms  the sender knows that it's stored, four services have it")
    for name, work in WORK.items():
        print(f"      + {stored + WAY + work + WAY:4.1f} ms  {name} is done, its box forgets 7001")
    waiting = RATE * NIGHT
    print(f"{clock(NIGHT)}  search is back: {waiting:,} messages wait = {waiting * SIZE / 1e6:.0f} MB")
    turn = NIGHT + ahead / SPEED
    print(f"{clock(turn)}  7001 has its turn, {(turn - paid) / 60:.0f} minutes old")
    empty = NIGHT + waiting / (SPEED - RATE)
    print(f"{clock(empty)}  the box is empty again")
    assert (waiting, turn, empty) == (835_200, 8400, 10_800)

def store():
    box, log = RATE * NIGHT * SIZE / 1e9, 1_000_000 * 7 * SIZE / 1e9
    print("subscribers  sent in a second   boxes, all away 2 h   log of 7 days")
    for n in (1, 5, 50):
        print(f"{n:11}  {n * RATE * SIZE / 1e6:13.3f} MB  {n * box:18.2f} GB  {log:11.2f} GB")
    print(f"the boxes hold more than the log from {int(log / box) + 1} sleepers on ({log / box:.2f})")
    assert round(5 * box, 3) == 4.176 and int(log / box) == 8

def redis():
    soft, hard, flow = 8 * 2**20, 32 * 2**20, RATE * SIZE
    reached = soft / flow
    print(f"8 MB waiting after {reached:.1f} s, 60 s above it: cut off after {reached + 60:.1f} s")
    print(f"thrown away: {int((reached + 60) * RATE):,} messages = {(reached + 60) * flow / 1e6:.1f} MB")
    print(f"32 MB would be reached after {hard / flow:.0f} s")
    print(f"32 MB before the 60 s are over: from {(hard - soft) / 60 / 1e6:.2f} MB/s on")
    assert reached + 60 < hard / flow

def disk():
    free, day = 100e9 - 50e6, 1_000_000 * SIZE
    print(f"one forgotten box: {day / 1e9:.0f} GB a day, 100 GB of free disk last {free / day:.2f} days")
    print(f"at the rate of Black Friday: {free / (RATE * SIZE) / 86400:.2f} days")

if __name__ == "__main__":
    parts = {"slow": slow, "store": store, "redis": redis, "disk": disk}
    if len(sys.argv) != 2 or sys.argv[1] not in parts:
        sys.exit("usage: python3 boxes.py " + " | ".join(parts))
    parts[sys.argv[1]]()
