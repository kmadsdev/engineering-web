# Step 1: a queue and a round.
# Run: python3 step1.py
from collections import deque


class Entry:                                  # one callback that stands in the queue
    def __init__(self, job, args):
        self.job, self.args, self.canceled = job, args, False

    def cancel(self):
        self.canceled = True


class Loop:
    def __init__(self):
        self.ready = deque()

    def soon(self, job, *args):
        self.ready.append(Entry(job, args))
        return self.ready[-1]

    def alive(self):
        return bool(self.ready)

    def collect(self):
        pass                                  # steps 2 and 3 fill the queue here

    def run_round(self):
        for _ in range(len(self.ready)):      # only those who stand in the queue now
            entry = self.ready.popleft()
            if not entry.canceled:
                try:
                    entry.job(*entry.args)
                except Exception as error:
                    print("a callback failed:", repr(error))

    def run(self):
        while self.alive():
            self.collect()
            self.run_round()


if __name__ == "__main__":
    loop = Loop()

    def visit(board, more=0):
        print("board", board)
        if more:
            loop.soon(visit, board, more - 1)

    loop.soon(visit, 3)
    loop.soon(visit, 9, 2)                    # Basti wants two more moves
    loop.soon(visit, 23)
    loop.run()
