# Step 4: a database that asks its files. Ten files, each with its own filter.
from step2 import Bloom

FILES, KEYS = 10, 2_000


class File:
    def __init__(self, rows):
        self.rows, self.filter = rows, Bloom(len(rows), 0.01)
        for key in rows:
            self.filter.add(key)


class Database:
    def __init__(self, files, use_filter):
        self.files, self.use_filter, self.reads = files, use_filter, 0

    def get(self, key):
        for file in self.files:              # the newest file first
            if self.use_filter and key not in file.filter:
                continue                     # certainly not in this file: no read
            self.reads += 1                  # here a real database reads the disk
            if key in file.rows:
                return file.rows[key]
        return None


if __name__ == "__main__":
    files = [File({f"record {i}": i for i in range(f * KEYS, (f + 1) * KEYS)}) for f in range(FILES)]
    there = [f"record {i}" for i in range(FILES * KEYS)]
    missing = [f"stranger {i}" for i in range(20_000)]
    print("20,000 questions each       reads without filter   with filter")
    for name, keys in (("records that are there", there), ("records that aren't", missing)):
        row = []
        for use_filter in (False, True):
            db = Database(files, use_filter)
            found = sum(db.get(k) is not None for k in keys)
            assert found == (20_000 if keys is there else 0)
            row.append(db.reads)
        print(f"{name:27} {row[0]:20,} {row[1]:13,}")
