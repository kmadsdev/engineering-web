# Step 3: the board finds, the line remembers the order. This is the LRU cache. Run: python3 step3.py
from step2 import Line, Node


class LRUCache:
    def __init__(self, places):
        if places < 0:
            raise ValueError("a cache can't have fewer than 0 places")
        self.places, self.board, self.line = places, {}, Line()     # board: number -> node

    def get(self, key, default=None):
        node = self.board.get(key)
        if node is None:
            return default
        self.move_to_front(node)
        return node.value

    def put(self, key, value):
        node = self.board.get(key)
        if node is not None:                        # known already: new trick, and to the front
            node.value = value
            self.move_to_front(node)
            return
        node = self.board[key] = Node(key, value)
        self.line.put_in_front(node)
        if len(self.board) > self.places:
            self.evict()

    def move_to_front(self, node):
        self.line.take_out(node)
        self.line.put_in_front(node)

    def evict(self):
        last = self.line.tail.prev
        self.line.take_out(last)
        del self.board[last.key]                    # that's why a node knows its own key


if __name__ == "__main__":
    party = LRUCache(4)
    for number, trick in [(1, "cartwheel"), (3, "whistles"), (7, "handstand"), (5, "juggles")]:
        party.put(number, trick)
    print("in line ", list(party.line.keys()), " on the board", sorted(party.board))
    print("call 3  ", party.get(3), list(party.line.keys()))
    party.put(8, "yodels")
    print("8 joins ", list(party.line.keys()), " on the board", sorted(party.board))
    print("call 1  ", party.get(1, "not in the room"))
