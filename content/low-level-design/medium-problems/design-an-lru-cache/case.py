# The fault that Python's lru_cache had until 3.7.2: a function that calls itself with the same argument.
# The old way is rebuilt here from the C code of 3.7.2. Run: python3 case.py
import functools
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step2 import Line, Node


class Remember:
    """Wraps a function and keeps its last results, like lru_cache."""

    def __init__(self, function, places, look_again):
        self.function, self.places, self.look_again = function, places, look_again
        self.board, self.line, self.full = {}, Line(), False

    def __call__(self, key):
        if key in self.board:
            node = self.board[key]
            self.line.take_out(node)
            self.line.put_in_front(node)
            return node.value
        value = self.function(key)                      # may call us again, with the same key
        if self.look_again and key in self.board:       # the repair: is it there by now?
            return value
        if not self.full:
            node = self.board[key] = Node(key, value)
            self.line.put_in_front(node)
            self.full = len(self.board) >= self.places
            return value
        oldest = self.line.tail.prev                    # full: the node of the oldest is used again
        self.line.take_out(oldest)
        if self.board.pop(oldest.key, None) is None:
            return value                                # not on the board? The node is lost
        oldest.key, oldest.value = key, value
        self.board[key] = oldest                        # if the key is there already, its first node is forgotten
        self.line.put_in_front(oldest)
        return value


def demo(make):
    """Raymond Hettinger's example from the bug report: ten places, and f(20) calls f(20) once."""
    again = [20]

    def f(x):
        if x in again:
            again.remove(x)
            remembered(x)
        return x
    remembered = make(f)
    for x in range(15):
        remembered(x)
    sizes = [state(remembered)]
    remembered(20)
    sizes.append(state(remembered))
    for x in range(100, 1100):
        remembered(x)
    sizes.append(state(remembered))
    return sizes


def state(cache):
    if hasattr(cache, "cache_info"):
        return cache.cache_info().currsize
    return len(cache.board), len(list(cache.line.keys()))


if __name__ == "__main__":
    print("(entries on the board, nodes in the line)      full      after f(20)   1,000 calls later")
    for name, look_again in (("as in 3.7.2", False), ("looks again", True)):
        a, b, c = demo(lambda f: Remember(f, 10, look_again))
        print(f"{name:44} {a!s:11} {b!s:13} {c}")
    print(f"{'lru_cache of this Python, currsize':44} " + "{!s:11} {!s:13} {}".format(*demo(functools.lru_cache(maxsize=10))))
