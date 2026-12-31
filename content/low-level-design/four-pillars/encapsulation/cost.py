# What does each design cost? One move of a visit to 6-8 and one back to 10-14, in nanoseconds per move.
# Run it alone: python3 cost.py. The rows take turns, and the fastest of 30 short rounds counts.
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1, step2, step3, step4, step5
N = 20_000

def open_fields():
    v = step1.DateRange(10, 14); t = time.perf_counter_ns()
    for _ in range(N):
        v.days[1] = 8; v.days[0] = 6
        v.days[1] = 14; v.days[0] = 10
    return time.perf_counter_ns() - t
def setters(module):
    v = module.DateRange(10, 14); t = time.perf_counter_ns()
    for _ in range(N):
        v.set_start(6); v.set_end(8)
        v.set_end(14); v.set_start(10)
    return time.perf_counter_ns() - t
def method():
    v = step4.DateRange(10, 14); t = time.perf_counter_ns()
    for _ in range(N):
        v.move(6, 8)
        v.move(10, 14)
    return time.perf_counter_ns() - t
def value():
    v = step5.DateRange(10, 14); t = time.perf_counter_ns()
    for _ in range(N):
        v = v.move(6, 8)
        v = v.move(10, 14)
    return time.perf_counter_ns() - t
class Plain:                                # the control: a new object with the question of design 4, nothing else
    def __init__(self, start, end):
        if start > end: raise ValueError
        self.start = start
        self.end = end
    def move(self, start, end):
        return Plain(start, end)
def plain():
    v = Plain(10, 14); t = time.perf_counter_ns()
    for _ in range(N):
        v = v.move(6, 8)
        v = v.move(10, 14)
    return time.perf_counter_ns() - t
def nothing():
    t = time.perf_counter_ns()
    for _ in range(N): pass
    return time.perf_counter_ns() - t

ROWS = {"empty loop": nothing, "1 open": open_fields, "2 setters": lambda: setters(step2),
        "3 checked": lambda: setters(step3), "4 one method": method, "5 value": value, "plain class": plain}
best = dict.fromkeys(ROWS, float("inf"))
for _ in range(30):
    for name, run in ROWS.items():
        best[name] = min(best[name], run())
for name in list(ROWS)[1:]:
    print(f"{name:13} {(best[name] - best['empty loop']) / N / 2:6.0f} ns per move")
