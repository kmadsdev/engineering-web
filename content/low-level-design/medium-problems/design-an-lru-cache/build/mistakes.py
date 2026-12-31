# Ten planted mistakes. How long must a row of calls be until the test sees them? Run: python3 mistakes.py
from step2 import Node
from step3 import LRUCache
from step4 import play, random_calls, shortest


class StaysOnBoard(LRUCache):
    """the one who leaves stays on the board"""
    def evict(self):
        self.line.take_out(self.line.tail.prev)


class PutStays(LRUCache):
    """put on a known key doesn't move it"""
    def put(self, key, value):
        if key in self.board:
            self.board[key].value = value
        else:
            super().put(key, value)


class SecondNode(LRUCache):
    """put on a known key makes a second node"""
    def put(self, key, value):
        node = self.board[key] = Node(key, value)
        self.line.put_in_front(node)
        if len(self.board) > self.places:
            self.evict()


class OneTooMany(LRUCache):
    """one place too many"""
    def __init__(self, places):
        super().__init__(places + 1)


class GetStays(LRUCache):
    """get doesn't move"""
    def get(self, key, default=None):
        return self.board[key].value if key in self.board else default


class OneHand(LRUCache):
    """step 2 is forgotten"""
    def move_to_front(self, node):
        node.prev.next = node.next
        self.line.put_in_front(node)


class FullFirst(LRUCache):
    """looks for a place before it looks for the key"""
    def put(self, key, value):
        if len(self.board) == self.places:
            self.evict()
        super().put(key, value)


class ZeroIsNothing(LRUCache):
    """takes an empty value for a miss"""
    def get(self, key, default=None):
        return super().get(key) or default


class RoomFirst(LRUCache):
    """makes room for a new key before it adds it"""
    def put(self, key, value):
        if key not in self.board and len(self.board) == self.places:
            self.evict()
        super().put(key, value)


class OneStep(LRUCache):
    """a hit moves one place forward, not to the front"""
    def move_to_front(self, node):
        front = node.prev
        if front is not self.line.head:             # change places with the neighbor in front
            self.line.take_out(node)
            node.prev, node.next = front.prev, front
            front.prev.next = node
            front.prev = node


MISTAKES = [StaysOnBoard, PutStays, SecondNode, OneTooMany, GetStays, OneHand, FullFirst, ZeroIsNothing, RoomFirst]


def show(row):
    return "not found" if row is None else " ".join(f"{what}({key})" for what, key in row)


if __name__ == "__main__":
    print(f"{'mistake':49} {'places':6}  {'shortest row, looking inside':42}  shortest row, only the answers")
    for wrong in MISTAKES:
        places = 0 if wrong is RoomFirst else 2
        inside, answers = (shortest(wrong, places, 5, look)[1] for look in ("last", "never"))
        assert inside is not None, wrong
        print(f"{wrong.__doc__:49} {places:6}  {show(inside):42}  {show(answers)}")
    assert shortest(RoomFirst, 2, 5)[1] is None and shortest(RoomFirst, 1, 5)[1] is None
    print("the last one with 1 or 2 places: not found in 9,330 rows each")
    assert shortest(OneStep, 2, 5)[1] is None
    print(f"{OneStep.__doc__}: not found in 9,330 rows with 2 places,")
    print(f"    but at random call {play(OneStep, 4, random_calls(70_000, 9, seed=4))} with 4 places")
