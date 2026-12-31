# One function, four kinds of source. It asks for bytes and never learns where they come from.
import os
import socket
import tempfile

WISHES = "418 birthday cake by six\n212 Crème brûlée, no nuts\n305 taxi at nine\n".encode()


def count_lines(fd):
    lines = calls = 0
    while True:
        piece = os.read(fd, 16)
        calls += 1
        if not piece:
            return lines, calls
        lines += piece.count(b"\n")


def can_go_back(fd):
    try:
        os.lseek(fd, 0, os.SEEK_SET)
        return "yes"
    except OSError as error:
        return os.strerror(error.errno)


with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "wishes.txt")
    with open(path, "wb") as file:
        file.write(WISHES)
    disk = os.open(path, os.O_RDONLY)
    pipe, end = os.pipe()
    os.write(end, WISHES)
    os.close(end)
    here, there = socket.socketpair()
    there.sendall(WISHES)
    there.close()
    for name, fd in ("file", disk), ("pipe", pipe), ("socket", here.fileno()):
        lines, calls = count_lines(fd)
        print(f"{name:<7} {lines} lines, {calls} calls, back to the start: {can_go_back(fd)}")
    pipe, end = os.pipe()
    os.write(end, b"418")                           # the rest isn't written yet
    print("16 bytes asked, only 3 there: read gives", len(os.read(pipe, 16)))
