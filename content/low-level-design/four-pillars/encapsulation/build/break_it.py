# Break it: one careless write and five attacks on "start <= end", against all five steps.
import importlib, itertools, os, pickle, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
STEPS = [importlib.import_module(f"step{n}") for n in range(1, 6)]
NAMES = ["1 open", "2 setters", "3 checked", "4 one method", "5 value"]

def broken(visit):
    start, end = visit.dates()
    return start > end

# How a caller moves a visit in each design. box[0] is the calendar's line for Elsbeth.
def open_move(box, start, end):
    box[0].days[0] = start
    box[0].days[1] = end
def setters_move(box, start, end):
    box[0].set_start(start)
    box[0].set_end(end)
def checked_later(box, start, end):         # to a later date the end has to go first
    box[0].set_end(end)
    box[0].set_start(start)
def method_move(box, start, end):
    box[0].move(start, end)
def value_move(box, start, end):
    box[0] = box[0].move(start, end)
EARLIER = [open_move, setters_move, setters_move, method_move, value_move]
LATER = [open_move, setters_move, checked_later, method_move, value_move]

def careless(n, visit):                     # only the end is changed, to the 8th
    if n == 0: visit.days[1] = 8
    elif n < 3: visit.set_end(8)
    else: visit = visit.move(10, 8) or visit
    return visit

def inner_list(n, visit):                   # write into the list that dates() returns
    visit.dates()[1] = 8
    return visit

def subclass(n, visit):                     # an heir that passes for a range, and lies
    class Liar(STEPS[n].DateRange):
        def dates(self):
            return [10, 8]
    return Liar(10, 14)

def real_name(n, visit):                    # past the two underscores
    if n == 0: visit.days[1] = 8
    elif n < 4: visit._DateRange__days[1] = 8
    else: object.__setattr__(visit, "end", 8)
    return visit

def forged_copy(n, visit):                  # pickle a copy, change one byte, unpickle it
    data = pickle.dumps(visit, 2)
    assert data.count(b"K\x0e") == 1        # "K" and one byte: the whole number 14
    return pickle.loads(data.replace(b"K\x0e", b"K\x08"))

def one_order(jobs, order):
    """Runs the jobs as threads, one line at a time, in the given order. Returns who could go at each step."""
    turn, back = [threading.Semaphore(0) for _ in jobs], threading.Semaphore(0)
    done, seen = [False] * len(jobs), []
    def body(i):
        def trace(frame, event, arg):
            code = frame.f_code
            if not (os.path.basename(code.co_filename).startswith("step") or code.co_name.endswith(("_move", "_later"))):
                return None                 # stop only at lines of the design and of its caller
            if event == "line":
                back.release(); turn[i].acquire()
            return trace
        turn[i].acquire()
        sys.settrace(trace)
        try: jobs[i]()
        except ValueError: pass             # refused: that caller gives up
        finally:
            sys.settrace(None); done[i] = True; back.release()
    threads = [threading.Thread(target=body, args=(i,), daemon=True) for i in range(len(jobs))]
    for i, t in enumerate(threads):         # each one runs up to its first line, and waits there
        t.start(); turn[i].release(); back.acquire()
    while not all(done):
        ready = [i for i in range(len(jobs)) if not done[i]]
        pick = order[len(seen)] if len(seen) < len(order) else ready[0]
        seen.append((pick, ready))
        turn[pick].release(); back.acquire()
    for t in threads: t.join()
    return seen

def two_threads(n, visit):
    """Joris moves the visit to 6-8 while Fleur moves it to 20-22: every order of their lines."""
    order, runs, bad = [], 0, 0
    while order is not None:
        box = [STEPS[n].DateRange(10, 14)]
        seen = one_order([lambda: EARLIER[n](box, 6, 8), lambda: LATER[n](box, 20, 22)], order)
        runs += 1; bad += broken(box[0])
        order = None
        for k in range(len(seen) - 1, -1, -1):     # the next order: the last place with another choice
            pick, ready = seen[k]
            if pick < ready[-1]:
                order = [p for p, _ in seen[:k]] + [ready[-1]]
                break
    return runs, bad

ATTACKS = [("careless write", careless), ("list handed out", inner_list), ("subclass", subclass),
           ("the real name", real_name), ("forged copy", forged_copy)]

if __name__ == "__main__":
    print(f"{'':16}" + "".join(f"{name:>14}" for name in NAMES))
    for title, attack in ATTACKS:
        row = []
        for n, step in enumerate(STEPS):
            try: row.append("BROKEN" if broken(attack(n, step.DateRange(10, 14))) else "holds")
            except ValueError: row.append("refused")
        print(f"{title:16}" + "".join(f"{cell:>14}" for cell in row))
    counts = [two_threads(n, None) for n in range(5)]
    print(f"{'two threads':16}" + "".join(f"{'BROKEN' if bad else 'holds':>14}" for _, bad in counts))
    print(f"{'  bad orders':16}" + "".join(f"{f'{bad} of {runs}':>14}" for runs, bad in counts))
