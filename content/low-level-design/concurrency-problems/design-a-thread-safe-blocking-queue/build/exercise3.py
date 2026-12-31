# Exercise 3: no place at all. put() comes back when somebody has the plate in their hands.
import collections, threading, time

class HandOver:
    def __init__(self):
        self.lock, self.offers = threading.Lock(), collections.deque()
        self.offered, self.taken = threading.Condition(self.lock), threading.Condition(self.lock)

    def put(self, item):
        with self.lock:
            offer = [item, False]
            self.offers.append(offer)
            self.offered.notify()
            while not offer[1]: self.taken.wait()         # my own offer, not just any
    def take(self):
        with self.lock:
            while not self.offers: self.offered.wait()
            offer = self.offers.popleft()
            offer[1] = True
            self.taken.notify_all()                       # the cooks wait for different offers, so all must look
            return offer[0]

if __name__ == "__main__":
    queue, back = HandOver(), []
    cook = threading.Thread(target=lambda: (queue.put("A"), back.append("cook")))
    cook.start()
    while not queue.offers: time.sleep(0.001)
    print("the cook holds out a plate, and is back at work:", bool(back))
    print("taken:", queue.take()); cook.join()
    print("back at work now:", bool(back))
    got, cooks = [], [threading.Thread(target=lambda c=c: [queue.put((c, n)) for n in range(1000)]) for c in range(4)]
    guests = [threading.Thread(target=lambda: [got.append(queue.take()) for _ in range(1000)]) for _ in range(4)]
    for thread in cooks + guests: thread.start()
    for thread in cooks + guests: thread.join()
    print(len(got), "plates from four cooks to four guests, all different:", len(set(got)) == 4000)
