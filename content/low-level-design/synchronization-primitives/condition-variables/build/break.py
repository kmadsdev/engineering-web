# Break it: the three afternoons with real threads. Each one ends by itself.
import sys, threading, time
from condition import Condition, Lock
from nest import Nest

def until(true):                                       # waits for a state, for 5 seconds at most
    end = time.monotonic() + 5
    while not true():
        assert time.monotonic() < end, "that took too long"
        time.sleep(0.001)

def start(work):
    thread = threading.Thread(target=work, daemon=True)
    thread.start()
    return thread

def late():                                            # first afternoon: the tag comes after the door is open
    on_the_way, called = threading.Event(), threading.Event()
    class Late(Condition):
        def wait(self):
            tag = Lock()
            tag.acquire()
            self.door.release()
            on_the_way.set()
            called.wait()                              # strolls to the hay until Grandpa has called
            self.board.append(tag)
            tag.acquire()
            self.door.acquire()
    nest = Nest()
    nest.egg_there = Late(nest.door)
    minh = start(nest.take)
    on_the_way.wait()
    nest.put("egg")                                    # the board is still empty: nobody is woken
    called.set()
    minh.join(2)
    print("late:  after 2 seconds Minh", "is still asleep," if minh.is_alive() else "has eaten,", len(nest.eggs), "egg in the nest")

def with_if():                                         # second afternoon: Linh comes in before the woken Minh
    nest, words = Nest(), []
    def minh():
        with nest.door:
            if not nest.eggs:                          # the mistake
                nest.egg_there.wait()
            try:
                nest.eggs.pop(0)
            except IndexError as error:
                words.append(f"IndexError: {error}")
    child = start(minh)
    until(lambda: nest.egg_there.board)
    with nest.door:                                    # one visit: the egg, the wake-up, and Linh is faster
        nest.eggs.append("egg")
        nest.egg_there.notify()
        nest.eggs.pop(0)
    child.join(5)
    print("if:    Minh reaches into the nest,", words[0])

def one_board():                                       # third afternoon: everybody's tag hangs on the same board
    nest = Nest()
    nest.room_there = board = nest.egg_there
    children = [start(nest.take)]
    until(lambda: len(board.board) == 1)               # Minh sleeps
    children.append(start(nest.take))
    until(lambda: len(board.board) == 2)               # Linh sleeps
    with nest.door:                                    # Grandpa brings an egg and is back at once with the next
        nest.eggs.append("first egg")
        board.notify()
        tag = Lock()                                   # by hand what wait() does, before Minh can get in
        tag.acquire()
        board.board.append(tag)
    grandpa_woken = tag.acquire(timeout=2)
    asleep = sum(child.is_alive() for child in children) + (not grandpa_woken)
    print(f"board: after 2 seconds {asleep} are asleep, Grandpa with an egg in his hand. Eggs in the nest: {len(nest.eggs)}")

if __name__ == "__main__":
    ways = {"late": late, "if": with_if, "board": one_board}
    if len(sys.argv) > 1 and sys.argv[1] not in ways:
        sys.exit("Name one of these: late, if, board")
    for name in sys.argv[1:] or ways:
        ways[name]()
