# Step 2: find a place in the folder, refuse a damaged sheet, and open the folder again after a crash.
import os, struct, tempfile, zlib
from bisect import bisect_right
from step1 import OUTSIDE, birds, sheet


class Folder:
    def __init__(self, path):
        self.file, self.places, self.next = open(path, "a+b"), [], 0      # places: (first number, place in the file)
        size, at = os.path.getsize(path), 0
        while at + OUTSIDE.size <= size:                                  # after a restart: walk from sheet to sheet
            self.file.seek(at)
            number, count, length, _ = OUTSIDE.unpack(self.file.read(OUTSIDE.size))
            if at + OUTSIDE.size + length > size:
                break
            self.places.append((number, at))
            self.next, at = number + count, at + OUTSIDE.size + length
        self.file.truncate(at)                                            # half a sheet at the end is cut off
        self.end = at

    def put(self, raw):
        if len(raw) < OUTSIDE.size:
            raise ValueError("not a sheet")
        _, count, size, check = OUTSIDE.unpack_from(raw)
        if count == 0 or OUTSIDE.size + size != len(raw) or zlib.crc32(raw[OUTSIDE.size:]) != check:
            raise ValueError("damaged sheet")
        first = self.next
        self.file.write(struct.pack(">q", first) + raw[8:])               # the stamp: 8 bytes. The rest goes in as it came
        self.file.flush()
        self.places.append((first, self.end))
        self.next, self.end = first + count, self.end + len(raw)
        return first

    def read(self, number, limit=None, most=1 << 20):                     # whole sheets, from the one that holds this number
        limit = self.next if limit is None else limit
        if not 0 <= number < limit:
            return b""
        i = bisect_right(self.places, (number, self.end)) - 1
        stop = i + 1
        while stop < len(self.places) and self.places[stop][0] < limit and self.places[stop][1] - self.places[i][1] < most:
            stop += 1
        till = self.places[stop][1] if stop < len(self.places) else self.end
        self.file.seek(self.places[i][1])
        return self.file.read(till - self.places[i][1])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        path = os.path.join(home, "17")
        folder = Folder(path)
        for n in range(3):
            folder.put(sheet([f"gull {n * 16 + i}" for i in range(16)]))
        got = list(birds(folder.read(20)))
        print("asked for bird 20 on: got", len(got), "birds, the first is", got[0])
        try:
            folder.put(sheet(["gull"])[:-1] + b"?")
        except ValueError as no:
            print("one letter changed on the way:", no)
        with open(path, "ab") as torn:
            torn.write(sheet(["a stork"])[:20])                           # the power fails in the middle of a write
        again = Folder(path)
        print("opened again: the next bird is", again.next, "and the file has", os.path.getsize(path), "bytes, as before:", folder.end)
