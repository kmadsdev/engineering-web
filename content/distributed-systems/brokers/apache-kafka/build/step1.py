# Step 1: a folder. Jarle stamps a number on a sheet and puts it at the end. He uses the outside of the sheet, not the birds.
import os, struct, tempfile, zlib

OUTSIDE = struct.Struct(">qHII")          # number of the first bird, how many birds, how many bytes, checksum of the inside


def sheet(birds):                         # Ragnhild's work: the outside with an empty number, then the birds
    inside = b"".join(struct.pack(">H", len(b.encode())) + b.encode() for b in birds)
    return OUTSIDE.pack(-1, len(birds), len(inside), zlib.crc32(inside)) + inside


def birds(raw):                           # a reader's work: open the sheets and number the birds
    at = 0
    while at < len(raw):
        number, count, size, _ = OUTSIDE.unpack_from(raw, at)
        at += OUTSIDE.size
        for i in range(count):
            n, = struct.unpack_from(">H", raw, at)
            yield number + i, raw[at + 2:at + 2 + n].decode()
            at += 2 + n


class Folder:
    def __init__(self, path):
        self.file, self.next = open(path, "a+b"), 0

    def put(self, raw):
        first, count = self.next, int.from_bytes(raw[8:10], "big")
        self.file.write(struct.pack(">q", first) + raw[8:])               # the stamp: 8 bytes. The rest goes in as it came
        self.file.flush()
        self.next += count
        return first

    def everything(self):
        self.file.seek(0)
        return self.file.read()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        folder = Folder(os.path.join(home, "17"))
        for n in range(3):
            raw = sheet([f"gull {n * 16 + i}" for i in range(16)])
            print(f"sheet {n + 1}: 16 birds, {len(raw)} bytes, stamped {folder.put(raw)}. The next bird is {folder.next}")
        print("a reader opens them:", list(birds(folder.everything()))[-1])
        print("the last sheet without its stamp is as Ragnhild sent it:", folder.everything().endswith(raw[8:]))
