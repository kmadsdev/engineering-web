"""The Python queue of this page with 4 pairs, for comparison with Speed.java. About 3 seconds. Run: python3 speed_python.py"""
import pathlib, sys, threading, time
sys.path.insert(0, str(pathlib.Path(__file__).with_name("build")))
from step4 import BlockingQueue, Closed

def one_round(places, pairs=4, each=5_000):
    queue, taken = BlockingQueue(places), []
    def cook():
        for n in range(each): queue.put(n)
    def guest():
        mine = 0
        try:
            while True: queue.take(); mine += 1
        except Closed: taken.append(mine)
    cooks, guests = [[threading.Thread(target=work) for _ in range(pairs)] for work in (cook, guest)]
    begin = time.perf_counter()
    for thread in cooks + guests: thread.start()
    for thread in cooks: thread.join()
    queue.close()
    for thread in guests: thread.join()
    seconds = time.perf_counter() - begin
    assert sum(taken) == pairs * each
    return pairs * each / seconds / 1e6

rounds = {16: [], 1024: []}
for _ in range(9):
    for places in rounds: rounds[places].append(one_round(places))
for places, speeds in rounds.items():
    print(f"{places:5} places, 4 pairs, in Python: best of 9 {max(speeds):5.2f}, the middle one {sorted(speeds)[4]:5.2f} million items per second")
