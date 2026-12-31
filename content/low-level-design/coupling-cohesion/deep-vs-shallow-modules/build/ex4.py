# Exercise 4: "one program at a time" was a rule in the user's head. Now the book keeps it (Mac and Linux).
import fcntl
import os
import tempfile

from step3 import WishBook


class SafeBook(WishBook):
    def __init__(self, path):
        self._lock = open(path + ".lock", "w")      # not the book itself: _tidy puts a new file in its place
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            self._lock.close()
            raise RuntimeError("another program has this book open") from None
        super().__init__(path)


with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "wishes.txt")
    one, two = WishBook(path), WishBook(path)
    one.put("418", "birthday cake by six")
    print("without a lock, the second one sees:", two.get("418"))
    for hour in range(120):
        two.put("305", f"taxi at {hour % 24}")      # the second one tidies the file, by what it knows
    print("and afterwards the file says:", WishBook(path).get("418"))
    safe = SafeBook(path + "2")
    safe.put("418", "birthday cake by six")
    try:
        SafeBook(path + "2")
    except RuntimeError as error:
        print("with a lock:", error)
    del safe                                        # the lock ends with its owner
    print("afterwards:", SafeBook(path + "2").get("418"))
