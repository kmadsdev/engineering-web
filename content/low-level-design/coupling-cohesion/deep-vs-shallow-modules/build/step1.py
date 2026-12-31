# Step 1: the folder. Seven classes keep the guests' wishes, and the user holds them together.
import os
import tempfile


class WishFile:
    def __init__(self, path):
        self.stream = open(path, "ab+")

    def flush(self):
        self.stream.flush()

    def close(self):
        self.stream.close()


class WishCodec:
    def __init__(self, encoding):
        self.encoding = encoding

    def encode(self, room, wish):
        return f"{room} {wish}\n".encode(self.encoding)

    def decode(self, line):
        return line.decode(self.encoding).rstrip("\n").split(" ", 1)


class WishLog:
    def __init__(self, file, codec):
        self.file, self.codec = file, codec

    def append(self, room, wish):
        self.file.stream.write(self.codec.encode(room, wish))

    def records(self):
        self.file.stream.seek(0)
        return [self.codec.decode(line) for line in self.file.stream]


class WishIndex:
    def __init__(self):
        self.wishes = {}

    def load(self, log):
        for room, wish in log.records():
            self.set(room, wish)

    def set(self, room, wish):
        self.wishes[room] = wish

    def find(self, room):
        return self.wishes[room]


class WishRepository:
    def __init__(self, log, index):
        self.log, self.index = log, index

    def save(self, room, wish):
        self.log.append(room, wish)
        self.index.set(room, wish)

    def find(self, room):
        return self.index.find(room)


class WishService:
    def __init__(self, repository):
        self.repository = repository

    def save_wish(self, room, wish):
        self.repository.save(room, wish)

    def find_wish(self, room):
        return self.repository.find(room)


class WishDesk:
    def __init__(self, service):
        self.service = service

    def put(self, room, wish):
        self.service.save_wish(room, wish)

    def get(self, room):
        return self.service.find_wish(room)


def open_desk(path):                      # what every user has to write, in this order
    file = WishFile(path)
    log = WishLog(file, WishCodec("utf-8"))
    index = WishIndex()
    index.load(log)                       # forget it, and the old wishes are gone
    return file, WishDesk(WishService(WishRepository(log, index)))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "wishes.txt")
        file, desk = open_desk(path)
        desk.put("418", "birthday cake by six")
        file.flush()                      # forget it, and a crash takes the wish along
        file.close()
        file, desk = open_desk(path)
        print("after a restart, 418:", desk.get("418"))
        file.close()
