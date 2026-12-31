# The sums of the page: the reading room, 200 threads on a slow day, ten connections. Run: python3 sums.py [room|pool|database]
import heapq
import sys


def room(desks, keeps, closes=240, read=5, cellar=20):
    """Each reader reads, waits for a book, reads again. Who came first goes first. How many are through, how many boxes?"""
    free = [0] * desks                                   # when each desk is free again
    back = []                                            # (when the book comes, whose)
    new, through, most = 0, 0, 0
    while True:
        now = heapq.heappop(free)
        if now >= closes:
            return through, most
        if keeps:
            through += now + 2 * read + cellar <= closes
            heapq.heappush(free, now + 2 * read + cellar)
        elif back and back[0][0] <= now:
            heapq.heappop(back)
            through += now + read <= closes
            heapq.heappush(free, now + read)
        else:
            new += 1
            heapq.heappush(free, now + read)
            heapq.heappush(back, (now + read + cellar, new))
            most = max(most, sum(book > now + read for book, _ in back))


def pool(wait_ms, threads=200, work_ms=10, cores=8):
    """Requests a second that a number of threads, and the cores, can finish."""
    return min(threads / (work_ms + wait_ms) * 1000, cores / work_ms * 1000)


def database(tasks, connections=10, query_ms=5, patience_ms=1000):
    """All ask at once. How many get a connection before their patience ends?"""
    served = 0
    for i in range(tasks):
        if i // connections * query_ms <= patience_ms:
            served += 1
    return served, (tasks - 1) // connections * query_ms


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("room", "all"):
        for keeps in (True, False):
            t, b = room(8, keeps)
            assert t == (64 if keeps else 184)
            print("%-30s %3d readers are through in 4 hours, at most %d boxes" % ("the desk is kept" if keeps else "a box on the shelf", t, 0 if keeps else b))
    if what in ("pool", "all"):
        print("%12s %14s %16s %18s" % ("the answer", "200 threads", "virtual threads", "waiting at 400/s"))
        for wait in (20, 100, 490, 1000, 10000):
            print("%9s ms %12s/s %14s/s %18s" % (format(wait, ","), format(round(pool(wait)), ","), format(round(pool(wait, 10**9)), ","), format(round(400 * wait / 1000), ",")))
        assert pool(490) == 400 and round(pool(10000)) == 20
    if what in ("database", "all"):
        for tasks in (200, 2000, 4000):
            served, last = database(tasks)
            print("%5d tasks at once: %4d get a connection within a second, the last would wait %d ms" % (tasks, served, last))
