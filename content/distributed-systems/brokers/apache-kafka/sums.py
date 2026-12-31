# Every sum about the reference cluster, with an assert for each result that the page works out by hand.
#   python3 sums.py            all parts      python3 sums.py network | disk | zones | rebuild | limit | partitions | cascade | failover | replay
import sys

CLICKS, SIZE, PARTS, COPIES, BROKERS, GROUPS = 1_000_000_000, 1000, 64, 3, 6, 3
MEAN = CLICKS * SIZE / 86400 / 1e6                      # MB/s
PEAK, PORT = 116.0, 1250.0                              # MB/s, 10 Gbit/s
DAYS, DISKS, DISK_MB, DISK_TB, TABLE_GB = 7, 4, 150, 2, 50
STORED = CLICKS * SIZE * DAYS * COPIES / 1e12           # TB


def load(write, alive, groups=GROUPS, replay=0.0):      # MB/s in and out of one broker, if `alive` of 6 are left
    kept = COPIES * alive / BROKERS                     # copies that still get new clicks. Kafka makes no new ones by itself
    return write * kept / alive, (write * (kept - 1) + write * groups + replay) / alive


def network():
    print("one broker, MB/s at the peak            in    out   of its port")
    for name, args in (("six brokers", (PEAK, 6)), ("one broker down", (PEAK, 5)), ("one zone down", (PEAK, 4)),
                       ("one zone down, a replay of all partitions", (PEAK, 4, GROUPS, 640))):
        i, o = load(*args)
        print(f"  {name:42}{i:5.1f} {o:6.1f} {100 * o / PORT:6.1f} %")
    assert round(load(PEAK, 6)[0], 1) == 58.0 and round(load(PEAK, 6)[1], 1) == 96.7


def disk():
    each = STORED / BROKERS
    print(f"stored: {STORED:.0f} TB, {each:.1f} TB per broker = {100 * each / DISKS / DISK_TB:.0f} % of {DISKS * DISK_TB} TB")
    print(f"after a broker is gone for good: {STORED / 5:.1f} TB per broker = {100 * STORED / 5 / DISKS / DISK_TB:.0f} %")
    for name, write in (("average", MEAN), ("yearly peak", PEAK)):
        i = load(write, 6)[0]
        print(f"written per broker, {name}: {i:.1f} MB/s. {TABLE_GB} GB of page cache hold the last {TABLE_GB * 1000 / i / 60:.0f} minutes")
    assert each == 3.5


def zones():
    month = MEAN * 86400 * 30 / 1e6                     # TB a month
    rows = {"producer to leader": 2 / 3, "leader to two copies": 2, "leader to three groups": 3 * 2 / 3}
    for name, times in rows.items():
        print(f"{name:24}{times:5.2f} x {month:.0f} TB = {times * month:4.0f} TB = ${times * month * 20:5,.0f}")
    total = sum(rows.values()) * month
    print(f"together                              {total:4.0f} TB = ${total * 20:5,.0f} a month")
    print(f"readers take the copy in their zone   {total - 2 * month:4.0f} TB = ${(total - 2 * month) * 20:5,.0f} a month")
    assert round(total) == 140


def rebuild_hours(limit, inflow):
    return 3.5e6 / (limit - inflow) / 3600 if limit > inflow else float("inf")


def rebuild():
    print("limit MB/s    average traffic    all day at the yearly peak")
    for limit in (25, 50, 100, 200, 600):
        a, b = (rebuild_hours(limit, load(w, 6)[0]) for w in (MEAN, PEAK))
        print(f"{limit:7}   {a:12.1f} h   {'never' if b == float('inf') else format(b, '.1f') + ' h':>14}")
    assert round(rebuild_hours(50, load(MEAN, 6)[0]), 1) == 22.0


def partitions():
    print(f"clicks in one partition: {CLICKS / 86400 / PARTS:,.0f} a second on average, {10 * CLICKS / 86400 / PARTS:,.0f} at the yearly peak")
    for name, rate in (("search, stores", 10000), ("fraud, 2 ms for each click", 500), ("fraud with 4 lanes", 2000)):
        need = -(-PEAK * 1e6 / SIZE // rate)
        print(f"  {name:28}{rate:6,}/s in one partition: at least {need:.0f} partitions")
    print(f"copies on one broker: {PARTS * COPIES / BROKERS:.0f}, leaders: 10 or 11")


def cascade():
    print("brokers   each may carry at most   at 80 %, after one failure")
    for n in (3, 4, 6, 12):
        print(f"{n:5}   {100 * (n - 1) / n:15.0f} %   {80 * n / (n - 1):21.0f} %")


def limit():
    for name, write in (("average", MEAN), ("yearly peak", PEAK)):
        print(f"done in 12 hours, {name}: at least {load(write, 6)[0] + 3.5e6 / 43200:.0f} MB/s")


def failover():
    buffers = 8 * 32 * 2 ** 20 / 1e6                    # MB in all collectors
    print("a request is answered when all its partitions are. Only the broker in the same zone shares none with the dead one")
    for name, write in (("average", MEAN), ("yearly peak", PEAK)):
        waits = write * (BROKERS - 1) / BROKERS
        print(f"{name:12} {waits:5.1f} MB/s wait. In 9 s: {waits * 9:4.0f} MB. The buffers hold {buffers:.0f} MB = {buffers / waits:4.1f} s")
    led = PEAK / BROKERS                                # broker 6 can't even say that it's gone: requests to it run into the timeout
    stuck = buffers / (BROKERS - 1)                     # of the five sixths that wait at 9 s, one is for what broker 6 led
    again = (buffers - stuck) / led
    print(f"what broker 6 led waits 30 s, {led:.1f} MB/s. At 9 s it holds {stuck:.0f} MB of the buffers, {again:.0f} s later all {buffers:.0f} MB")
    print(f"  with larger buffers: {led * 30 / 8:.0f} MB for each collector in 30 s")
    print(f"enough for 9 s at the peak: {PEAK * 5 / 6 * 9 / 8:.0f} MB for each collector")
    assert round(PEAK * 5 / 6) == 97 and round(again) == 11


def replay():
    week = CLICKS * SIZE * DAYS / 1e12                  # a reader takes each click once, not its copies
    print(f"{week:.0f} TB at 6 x 10 MB/s: {week * 1e6 / 60 / 3600:.0f} hours")
    assert week == 7


PARTS_OF_PAGE = dict(network=network, disk=disk, zones=zones, rebuild=rebuild, limit=limit, partitions=partitions, cascade=cascade, failover=failover, replay=replay)
if __name__ == "__main__":
    for name in sys.argv[1:] or PARTS_OF_PAGE:
        PARTS_OF_PAGE[name]()
