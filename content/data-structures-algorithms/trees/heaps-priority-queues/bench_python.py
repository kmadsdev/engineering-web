# Take the earliest out, put a new one in: four ways to keep the queue. Run: python3 bench_python.py
import bisect, heapq, platform, random, subprocess, sys, time

def heap_way(queue, wait):
    for w in wait:
        now = heapq.heappop(queue)
        heapq.heappush(queue, now + w)

def line_way(queue, wait):                                 # sorted, the earliest at the end: numbers with a minus
    for w in wait:
        now = -queue.pop()
        bisect.insort(queue, -(now + w))

def sort_way(queue, wait):                                 # sorted anew after each new one
    for w in wait:
        now = -queue.pop()
        queue.append(-(now + w))
        queue.sort()

def search_way(queue, wait):                               # a pile, searched each time
    for w in wait:
        now = min(queue)
        queue[queue.index(now)] = queue[-1]
        queue.pop()
        queue.append(now + w)

def fresh(name, start):
    if name in ("sorted list", "sort anew"):
        return sorted(-x for x in start)
    return sorted(start) if name == "heap" else start[:]   # a sorted list is a heap already

if __name__ == "__main__":
    ways = [("heap", heap_way, 2_000), ("sorted list", line_way, 20), ("sort anew", sort_way, 10), ("search", search_way, 8)]
    rng, wide = random.Random(22), 1.0
    chip = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip() or platform.machine()
    print(f"{chip}, Python {platform.python_version()}, µs for one pop and one push, fastest of 15 rounds")
    print("entries  " + "".join(f"{name:>14}" for name, _, _ in ways))
    for n in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
        start = [rng.random() for _ in range(n)]
        plan = []
        for name, way, least in ways:
            steps = max(least, min(2_000, 400_000 // n))
            wait = [(k + 0.5) / steps for k in range(steps)]    # short and long waits alike, the same in each round
            rng.shuffle(wait)
            plan.append((way, fresh(name, start), wait, []))
        for _ in range(15):                                # short rounds, and the four ways take turns
            for way, queue, wait, runs in plan:
                begin = time.perf_counter()
                way(queue, wait)
                runs.append((time.perf_counter() - begin) / len(wait) * 1e6)
        wide = max([wide] + [sorted(runs)[7] / min(runs) for *_, runs in plan])
        same = [rng.random() for _ in range(20)]
        left = []                                          # all four must leave the same queue
        for name, way, _ in ways:
            queue = fresh(name, start)
            way(queue, same)
            left.append(sorted(abs(x) for x in queue))
        assert all(x == left[0] for x in left)
        print(f"{n:9,}" + "".join(f"{min(runs):14.2f}" for *_, runs in plan))
    print(f"middle round of a cell at most {wide:.1f} times its fastest")
