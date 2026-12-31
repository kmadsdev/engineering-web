# A pool of 80 threads on 8 cores gets 2,000 tasks a second for ten seconds, and can do 1,600.
# Whoever asked goes away after 1,000 ms. A model without threads: every task comes on the dot.
# Run: python3 overload.py          or with more patient callers: python3 overload.py 5000          or: python3 overload.py curve
import heapq
import sys

TALK, MUSIC, CORES, THREADS = 5.0, 45.0, 8, 80
PATIENCE = int(sys.argv[1]) if len(sys.argv) == 2 and sys.argv[1] in ("500", "1000", "2000", "5000") else 1000
PLANS = {"no limit": (None, None), "limit 100": (100, None), "no limit, skips whoever is gone": (None, PATIENCE),
         "no limit, skips who can't be served in time": (None, PATIENCE - TALK - MUSIC)}


def run(limit, oldest, rate=2000, seconds=10):
    """One dict per task: came, state (refused, skipped, in time, late), how long it took."""
    threads, cores = [0.0] * THREADS, [0.0] * CORES
    waiting, tasks = [], []                                     # start times of the tasks that wait
    for i in range(rate * seconds):
        came = i * 1000 / rate
        while waiting and waiting[0] <= came:
            heapq.heappop(waiting)
        if limit is not None and len(waiting) >= limit:
            tasks.append((came, "refused", 0, len(waiting)))
            continue
        free = threads[0]
        start = max(came, free)
        if oldest is not None and start - came > oldest:
            heapq.heappush(waiting, start)
            tasks.append((came, "skipped", start - came, len(waiting)))
            continue
        core = max(start, cores[0])
        heapq.heapreplace(cores, core + TALK)
        heapq.heapreplace(threads, core + TALK + MUSIC)
        if start > came:
            heapq.heappush(waiting, start)
        took = core + TALK + MUSIC - came
        tasks.append((came, "in time" if took <= PATIENCE else "late", took, len(waiting)))
    return tasks


def middle(tasks):
    """The middle one of the answers to tasks that came in the last second."""
    took = sorted(t[2] for t in tasks if t[1] in ("in time", "late") and t[0] >= 9000)
    return took[len(took) // 2]


def per_second(tasks):
    return [sum(state == "in time" for came, state, _, _ in tasks if s <= came / 1000 < s + 1) for s in range(10)]


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["curve"], [str(PATIENCE)]):
        sys.exit("usage: python3 overload.py [curve | 500 | 1000 | 2000 | 5000]")
    if sys.argv[1:] == ["curve"]:
        for name, plan in PLANS.items():
            print(f"{name:44}", *per_second(run(*plan)))
    else:
        print("of 20,000 tasks                               in time   too late  refused  skipped   longest queue   last second: one answer takes")
        for name, plan in PLANS.items():
            tasks = run(*plan)
            count = lambda word: sum(t[1] == word for t in tasks)
            print(f"{name:44} {count('in time'):8,} {count('late'):9,} {count('refused'):8,} {count('skipped'):8,} {max(t[3] for t in tasks):11,}   {middle(tasks):15,.0f} ms")
        first = next((t[0] for t in run(None, None) if t[1] == "late"), None)
        if first is not None:
            print(f"without a limit, the first answer that's too late belongs to a task that came at {first / 1000:.2f} s")
            assert abs(first / 1000 - (PATIENCE - 50) * 1.6 / 400) < 0.05   # by hand: that many tasks in line, 400 more each second
