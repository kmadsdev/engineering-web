# A heap in a plain list: the earliest is always at place 0. Run: python3 step1.py
def push(heap, item):
    heap.append(item)                                      # the first free place
    i = len(heap) - 1
    while i > 0 and heap[i] < heap[(i - 1) // 2]:          # earlier than the one above?
        heap[i], heap[(i - 1) // 2] = heap[(i - 1) // 2], heap[i]
        i = (i - 1) // 2

def sink(heap, i):
    while True:
        child = 2 * i + 1                                  # the left one of the two below
        if child + 1 < len(heap) and heap[child + 1] < heap[child]:
            child += 1                                     # the right one is earlier
        if child >= len(heap) or not heap[child] < heap[i]:
            return
        heap[i], heap[child] = heap[child], heap[i]
        i = child

def pop(heap):
    first, last = heap[0], heap.pop()                      # an empty heap: IndexError
    if heap:
        heap[0] = last                                     # the last one fills the hole at the top
        sink(heap, 0)
    return first

if __name__ == "__main__":
    yard = [20, 50, 35, 245, 75, 160, 45]
    push(yard, 30)
    print("after push 30:", yard)
    print("pop gives", pop(yard), "  left:", yard)
    print("all the others:", [pop(yard) for _ in range(len(yard))])
