# Step 2: a line in which everybody holds two hands. Leaving and joining cost six steps. Run: python3 step2.py
class Node:
    __slots__ = ("key", "value", "prev", "next")    # prev: the hand toward the front, next: toward the end

    def __init__(self, key=None, value=None):
        self.key, self.value, self.prev, self.next = key, value, None, None


class Line:
    def __init__(self):
        self.head, self.tail = Node("head"), Node("tail")   # Cyprian and Winifred: they never leave
        self.head.next, self.tail.prev = self.tail, self.head

    def take_out(self, node):
        node.prev.next = node.next                  # 1  the one in front takes the hand of the one behind
        node.next.prev = node.prev                  # 2  and the other way round

    def put_in_front(self, node):
        node.prev = self.head                       # 3
        node.next = self.head.next                  # 4
        self.head.next.prev = node                  # 5
        self.head.next = node                       # 6

    def keys(self, way="next"):
        node = getattr(self.head if way == "next" else self.tail, way)
        while node is not self.head and node is not self.tail:
            yield node.key
            node = getattr(node, way)


if __name__ == "__main__":
    line, dancer = Line(), {}
    for number in (1, 3, 7, 5):
        dancer[number] = Node(number)
        line.put_in_front(dancer[number])
    print("front to end", list(line.keys()), "  end to front", list(line.keys("prev")))
    line.take_out(dancer[3])
    print("3 let go    ", list(line.keys()), "     end to front", list(line.keys("prev")))
    line.put_in_front(dancer[3])
    print("3 in front  ", list(line.keys()), "  end to front", list(line.keys("prev")))
