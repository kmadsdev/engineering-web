# Break it: a slow room for the bags. One visitor at a time, 15 ms each. Run: python3 break1.py
import multiprocessing, time
import step1
from step2 import rush
from step3 import Balancer

class SlowStore(step1.Shop):
    door = None
    def cart(self, visitor, thing):
        with self.door:                         # one door for all servers together
            time.sleep(0.015)
        return []

def server(door, pipe):
    step1.WORK, SlowStore.door = 0.015, door    # 15 ms of its own work, then 15 ms in the store
    pipe.send(step1.serve(SlowStore))
    time.sleep(60)

if __name__ == "__main__":
    door, base = multiprocessing.Lock(), 0
    for count in (1, 2, 3, 4):
        Balancer.fleet = []
        for n in range(count):
            here, there = multiprocessing.Pipe()
            process = multiprocessing.Process(target=server, args=(door, there), daemon=True)
            process.start()
            Balancer.fleet.append((n, here.recv(), process))
        rate = rush(step1.serve(Balancer), clicks=90)
        base = base or rate
        print(f"servers: {count}  {rate:3.0f} clicks/s, {rate / base:.1f} times one server")
