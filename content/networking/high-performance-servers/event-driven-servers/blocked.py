# What one strip of a tenth of a second does to all other rooms. A room asks every 2 ms, a different one each time.
# At t = 100 ms room 12 sends "heart". Five servers: no strip at all, the nurse reads it, a doctor reads it, a doctor in pure Python,
# and the same with a shorter turn for each thread (python*).
# Run: python3 blocked.py (needs build/)
import os, selectors, subprocess, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Tablet
from step3 import Ward, heart
from step4 import WardWithDoctors

def python_heart():                                      # the same tenth of a second, but every step is Python's own
    end, n = time.thread_time() + 0.1, 0
    while time.thread_time() < end: n += 1
    return "heart: done\n"

WAYS = {"none": Ward, "nurse": Ward, "doctor": WardWithDoctors, "python": lambda: WardWithDoctors(python_heart), "python*": lambda: WardWithDoctors(python_heart)}

def serve(way):                                          # the child: serves until its parent is gone
    if way == "python*": sys.setswitchinterval(0.0002)   # threads change places after 0.2 ms, not after 5
    ward = WAYS[way](); print(ward.port, flush=True)
    while os.getppid() != 1: ward.turn()

def measure(way):
    child = subprocess.Popen([sys.executable, __file__, way], stdout=subprocess.PIPE, text=True)
    try:
        port = int(child.stdout.readline()); rooms = [Tablet(port) for _ in range(50)]
        for r in rooms: r.send("light\n"); r.line()
        panel = selectors.DefaultSelector()
        for r in rooms: r.asked = []; r.sock.setblocking(False); panel.register(r.sock, selectors.EVENT_READ, r)
        took, sent, start, strip = {}, 0, time.perf_counter(), way == "none"
        clock = lambda: (time.perf_counter() - start) * 1000
        while len(took) < 200:
            if not strip and clock() >= 100: rooms[12].sock.send(b"heart\n"); strip = True
            if sent < 200 and clock() >= sent * 2 + 1:   # on schedule, even if the last answers are missing
                r = rooms[[i for i in range(50) if i != 12][sent % 49]]; r.asked.append(sent); r.sock.send(b"water\n"); sent += 1
            for key, _ in panel.select(0.0002):
                for _ in range(key.fileobj.recv(4096).count(b"noted: water\n")):
                    i = key.data.asked.pop(0); took[i] = clock() - (i * 2 + 1)
        return [took[i] for i in range(200)]
    finally: child.kill(); child.wait(); child.stdout.close()

if __name__ == "__main__":
    if len(sys.argv) > 1: serve(sys.argv[1]); sys.exit()
    RUNS = 9                                             # printed is the smallest, because other programs can only add time
    alone, runs = [], {way: [] for way in WAYS}
    for _ in range(RUNS):                                # the ways take turns, so a disturbance hits all of them
        t = time.perf_counter(); heart(); alone.append((time.perf_counter() - t) * 1000)
        for way in WAYS: runs[way].append(measure(way))
    print(f"smallest of {RUNS} runs, in ms. The strip alone: {min(alone):.0f}")
    print("asked at, ms   waits for its answer, ms:", "  ".join(f"{w:>7}" for w in WAYS))
    for i in (45, 49, 50, 54, 62, 70, 78, 86, 94, 101, 109):
        print(f"{i * 2 + 1:12} {'':29}", "  ".join(f"{min(r[i] for r in runs[w]):7.1f}" for w in WAYS))
    for name, f in ("longest wait of a run", max), ("more than 5 ms, of 200", lambda v: sum(x > 5 for x in v)):
        print(f"{name:42}", "  ".join(f"{min(map(f, runs[w])):7.0f}" for w in WAYS))
