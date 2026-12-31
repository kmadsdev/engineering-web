# Answer 2: Java's rule without any thread. Run: python3 ex2.py CORE MAXIMUM QUEUE TASKS
import sys

try:
    core, most, limit, tasks = (int(word) for word in sys.argv[1:])
    assert 0 <= core <= most and 1 <= most and limit >= 0 and 1 <= tasks <= 1000
except (ValueError, AssertionError):
    sys.exit("usage: python3 ex2.py CORE MAXIMUM QUEUE TASKS, whole numbers, CORE at most MAXIMUM, up to 1000 tasks")
threads, tray = 0, 0
for task in range(1, tasks + 1):
    if threads < core or (tray == limit and threads < most):
        threads += 1
        print(f"task {task}: new thread, runs at once")
    elif tray < limit:
        tray += 1
        print(f"task {task}: waits in the queue")
    else:
        print(f"task {task}: refused")
