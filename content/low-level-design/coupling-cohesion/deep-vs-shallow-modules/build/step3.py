# Step 3: the concierge. The same work behind three methods, and nothing to remember in between.
import json
import os
import tempfile


class WishBook:
    """Keeps one wish per room in a file. A wish survives a crash of the program. A power cut can take wishes along.
    One program at a time: two of them would delete each other's wishes."""

    def __init__(self, path):
        self._path, self._wishes, self._lines = path, {}, 0
        good = 0
        if os.path.exists(path):
            with open(path, "rb") as file:
                for line in file:
                    if not line.endswith(b"\n"):
                        break                       # the program died in the middle of this line
                    self._apply(*json.loads(line))
                    good += len(line)
            os.truncate(path, good)

    def put(self, room, wish):
        """Replaces the room's older wish."""
        if not isinstance(room, str) or not isinstance(wish, str):
            raise TypeError("a room and a wish are texts")
        self._write(room, wish)

    def get(self, room):
        """The wish, or None."""
        return self._wishes.get(room)

    def delete(self, room):
        """Afterwards the room has no wish. True if there was one."""
        found = room in self._wishes
        if found:
            self._write(room, None)
        return found

    def _write(self, room, wish):
        line = json.dumps([room, wish]).encode() + b"\n"
        with open(self._path, "ab", buffering=0) as file:   # no buffer, so there's nothing to flush
            end = file.tell()
            if file.write(line) != len(line):
                file.truncate(end)                  # half a line: the disk is full
                raise OSError("no room for this wish")
        self._apply(room, wish)
        if self._lines > 100 and self._lines > 2 * len(self._wishes):
            self._tidy()

    def _apply(self, room, wish):
        self._lines += 1
        if wish is None:
            self._wishes.pop(room, None)
        else:
            self._wishes[room] = wish

    def _tidy(self):                                # more than half of the lines are out of date
        with open(self._path + ".new", "wb") as file:
            for pair in self._wishes.items():
                file.write(json.dumps(pair).encode() + b"\n")
            file.flush()
            os.fsync(file.fileno())                 # the new book first, then the old one may go
        os.replace(self._path + ".new", self._path)
        self._lines = len(self._wishes)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "wishes.txt")
        book = WishBook(path)
        book.put("418", "birthday cake by six")
        book = WishBook(path)
        print("after a restart, 418:", book.get("418"))
        print("212:", book.get("212"), "| delete 212:", book.delete("212"))
        for day in range(250):
            book.put("418", f"breakfast at {day % 4 + 7}")
        with open(path, "rb") as file:
            print("lines in the file after 250 more changes:", len(file.readlines()))
