# How long must a worker sleep until its write comes too late? Real processes, stopped with SIGSTOP.
# Lease 200 ms, extended every 60 ms: the 10 s and 3 s of the page, 50 times faster. B waits for the lock all the time.
# Run: python3 pauses.py [rounds]
import atexit, os, random, signal, subprocess, sys, threading, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Locks
from step2 import client, serve
from step3 import CheckingStore, Store

LEASE, EVERY, SIDE_BY_SIDE = 0.200, 0.060, 6


class Board(Locks):
    def extend(self, name, number):
        owner, mine, end = self.held.get(name, (None, 0, 0))
        if mine != number or self.clock() >= end:
            return False
        self.held[name] = (owner, mine, self.clock() + self.lease)
        return True


def worker(board, plain, checking):
    board, plain, checking = client(board), client(plain), client(checking)
    for line in sys.stdin:                          # one line = one job
        name = line.strip()
        number = board("acquire", name, "A")
        done = threading.Event()

        def extend():
            while not done.wait(EVERY) and board("extend", name, number):
                pass
        helper = threading.Thread(target=extend)
        helper.start()
        print("inside", flush=True)
        sys.stdin.readline()                        # comes while A is stopped, so A writes as soon as it wakes up
        plain("write", name, "A", number)
        print(checking("write", name, "A", number), flush=True)
        done.set()
        helper.join()


def one_round(a, name, pause, board, plain, checking):
    a.stdin.write(name + "\n"); a.stdin.flush(); a.stdout.readline()
    time.sleep(2 * EVERY + random.random() * EVERY)                    # any moment between two extensions
    os.kill(a.pid, signal.SIGSTOP)
    began, number = time.monotonic(), None
    a.stdin.write("go on\n"); a.stdin.flush()
    while time.monotonic() - began < pause:
        if number is None:
            with door:
                number = board.acquire(name, "B")
            if number:
                plain.write(name, "B", number)
                with store_door:
                    checking.write(name, "B", number)
        time.sleep(0.001)
    os.kill(a.pid, signal.SIGCONT)
    real = time.monotonic() - began
    answer = a.stdout.readline()
    return number is not None, number is not None and plain.read(name) == "A", answer.startswith("REFUSED"), \
        number is not None and checking.read(name) != "B", real


door, store_door = threading.Lock(), threading.Lock()


class Guarded:
    """The servers' calls and B's calls take turns."""
    def __init__(self, thing, lock): self.thing, self.lock = thing, lock

    def __getattr__(self, call):
        def turn(*args):
            with self.lock:
                return getattr(self.thing, call)(*args)
        return turn


def main(rounds):
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    board, plain, checking = Board(LEASE), Store(), CheckingStore()
    ports = [serve(Guarded(board, door), "acquire", "extend"), serve(plain, "write"), serve(Guarded(checking, store_door), "write")]
    team = [subprocess.Popen([sys.executable, __file__, "worker", *map(str, ports)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            for _ in range(SIDE_BY_SIDE)]
    atexit.register(lambda: [a.kill() for a in team])
    print(f"{rounds} rounds each, lease {LEASE * 1000:.0f} ms, extended every {EVERY * 1000:.0f} ms")
    print("mean pause   of the lease   B is inside   without numbers: B's file lost   with numbers: refused, lost   formula")
    for pause in (0.100, 0.130, 0.150, 0.160, 0.170, 0.180, 0.190, 0.210, 0.300):
        results, todo = [], iter(range(rounds))

        def shift(a):
            for n in todo_shared(todo):
                results.append(one_round(a, f"{pause}-{n}", pause, board, plain, checking))
        crew = [threading.Thread(target=shift, args=(a,)) for a in team]
        [t.start() for t in crew]; [t.join() for t in crew]
        both, taken, refused, lost, real = (sum(column) for column in zip(*results))
        real /= rounds                              # the mean of the pauses as they really were
        assert taken == refused == both and lost == 0 and len(results) == rounds
        formula = min(1, max(0, (real - (LEASE - EVERY)) / EVERY))
        print(f"{real * 1000:7.1f} ms {100 * real / LEASE:11.1f} % {both:13} {taken:31} {refused:22}, {lost:4} {100 * formula:7.0f} %")


def todo_shared(numbers, turn=threading.Lock()):
    while True:
        with turn:
            n = next(numbers, None)
        if n is None:
            return
        yield n


if __name__ == "__main__":
    if sys.argv[1:2] == ["worker"]:
        worker(*map(int, sys.argv[2:]))
    else:
        main(int(sys.argv[1]) if len(sys.argv) > 1 else 84)
