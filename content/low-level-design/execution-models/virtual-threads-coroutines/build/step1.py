# Step 1: one desk, and readers who get up by themselves.
# Run: python3 step1.py
from collections import deque


def reader(name, pages):
    for page in pages:
        print(name, "reads page", page)
        yield                                   # "the desk is free, my things are in the box"


def run(tasks):
    ready = deque(tasks)
    while ready:
        task = ready.popleft()
        try:
            next(task)                          # box down, go on where the last yield was
        except StopIteration:
            continue                            # that was the last page
        ready.append(task)


if __name__ == "__main__":
    run([reader("Adaeze", [118, 119, 120]), reader("Bruno", [7]), reader("Chiara", [40, 41])])
