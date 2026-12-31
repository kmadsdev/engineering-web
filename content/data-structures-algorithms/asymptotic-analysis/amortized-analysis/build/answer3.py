# answer3.py: a queue of two stacks, and its price in every row of up to 10 operations
from itertools import product


class Queue:
    def __init__(self):
        self.left, self.right, self.steps = [], [], 0

    def put(self, value):
        self.left.append(value)
        self.steps += 1

    def get(self):
        if not self.right:                      # turn the whole left stack over
            while self.left:
                self.right.append(self.left.pop())
                self.steps += 2
        self.steps += 1
        return self.right.pop()


rows = 0
for length in range(1, 11):
    for row in product("pg", repeat=length):
        queue, model, promised = Queue(), [], 0
        for step, operation in enumerate(row):
            if operation == "p":
                queue.put(step)
                model.append(step)
                promised += 3
            elif model:
                assert queue.get() == model.pop(0)
                promised += 1
            else:
                break
            assert queue.steps + 2 * len(queue.left) <= promised
        else:
            rows += 1
print(rows, "rows: 3 coins per put and 1 per get are always enough")
