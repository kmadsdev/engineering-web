# Step 4: the same 3,000 orders to both, the same answers, and both bills side by side.
import inspect
import os
import random
import tempfile

import step1
from step2 import SHALLOW, SHALLOW_TOLD, count, show
from step3 import WishBook

DEEP = [WishBook, WishBook.put, WishBook.get]
DEEP_TOLD = ["a room without a wish is None", "a crash is harmless, a power cut isn't", "one program at a time"]


def travels(module, value):
    """In how many functions does this value stand in the signature?"""
    found = [name for _, cls in inspect.getmembers(module, inspect.isclass) if cls.__module__ == module.__name__
             for name, function in inspect.getmembers(cls, inspect.isfunction)
             if value in inspect.signature(function).parameters]
    return len(found)


def same_answers(orders):
    dice, truth = random.Random(37), {}
    with tempfile.TemporaryDirectory() as folder:
        one, two = os.path.join(folder, "one"), os.path.join(folder, "two")
        file, desk = step1.open_desk(one)
        book = WishBook(two)
        for number in range(orders):
            room, wish = str(dice.randrange(100, 160)), f"wish {number} crème"
            if dice.random() < 0.5:
                desk.put(room, wish)
                file.flush()
                book.put(room, wish)
                truth[room] = wish
            elif room in truth:
                assert desk.get(room) == book.get(room) == truth[room]
            if number % 500 == 499:                 # everybody starts again from the file
                file.close()
                file, desk = step1.open_desk(one)
                book = WishBook(two)
        file.close()
    return len(truth)


if __name__ == "__main__":
    print("same answers for", same_answers(3000), "rooms")
    shallow, deep = count(SHALLOW, SHALLOW_TOLD), count(DEEP, DEEP_TOLD)
    show("shallow", shallow)
    show("deep", deep)
    import step3
    print("signatures that hold the wish: shallow", travels(step1, "wish"), "| deep", travels(step3, "wish"))
