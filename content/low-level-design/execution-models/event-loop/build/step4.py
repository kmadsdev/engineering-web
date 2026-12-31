# Step 4: a chess server for 2,000 connections, with one thread. A second process plays the players.
# Run: python3 step4.py        or, with fewer: python3 step4.py 100
import atexit
import errno
import random
import re
import socket
import struct
import subprocess
import sys
import time
from step3 import READ, WRITE, SocketLoop

MOVE = re.compile(rb"[a-h][1-8][a-h][1-8]")
LONGEST, FULL, SILENCE = 100, 65536, 30       # bytes of a line, bytes of unread answers, seconds


class Board:
    """The server's side of one connection: what has arrived, what has yet to leave, and a deadline."""
    def __init__(self, hall, sock):
        self.hall, self.sock, self.note, self.out = hall, sock, b"", b"welcome\n"
        sock.setblocking(False)
        self.deadline = hall.loop.later(SILENCE, self.close)
        self.watch()

    def watch(self):
        events = (READ if len(self.out) < FULL else 0) | (WRITE if self.out else 0)
        self.hall.loop.watch(self.sock, events, self.turn)

    def turn(self, sock):
        try:
            if self.out:
                try:
                    self.out = self.out[sock.send(self.out):]
                except (BlockingIOError, InterruptedError):
                    pass                      # the player takes nothing at the moment, but may have sent something
            if len(self.out) < FULL:
                data = sock.recv(4096)
                if not data:
                    return self.close()
                self.note += data
        except (BlockingIOError, InterruptedError):
            pass                              # nothing has arrived, the turn was for sending
        except OSError:
            return self.close()               # the player has left
        *lines, self.note = self.note.split(b"\n")
        for line in lines:
            self.out += b"ok " + line + b"\n" if MOVE.fullmatch(line) else b"what?\n"
            self.hall.moves += 1
        if len(self.note) > LONGEST:
            return self.close()
        if lines:
            self.deadline.cancel()
            self.deadline = self.hall.loop.later(SILENCE, self.close)
        self.watch()

    def close(self):
        self.deadline.cancel()
        self.hall.loop.unwatch(self.sock)
        self.sock.close()
        self.hall.boards.discard(self)


class Hall:
    def __init__(self, loop):
        self.loop, self.boards, self.moves, self.most = loop, set(), 0, 0
        self.door = socket.create_server(("127.0.0.1", 0), backlog=128)
        self.door.setblocking(False)
        self.open_door()

    def open_door(self):
        self.loop.watch(self.door, READ, self.enter)

    def enter(self, door):
        try:
            sock, _ = door.accept()
        except BlockingIOError:
            return
        except OSError:                       # no file descriptor left: shut the door for a moment
            self.loop.unwatch(door)
            self.loop.later(0.1, self.open_door)
            return
        self.boards.add(Board(self, sock))
        self.most = max(self.most, len(self.boards))


def allow_files(count):
    """Every connection is an open file, and many shells allow only 256."""
    try:
        import resource
    except ImportError:
        sys.exit("This step needs macOS or Linux.")
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if soft != resource.RLIM_INFINITY and soft < count:
        try:
            resource.setrlimit(resource.RLIMIT_NOFILE, (count, hard))
        except (ValueError, OSError):
            sys.exit(f"This system allows {soft} open files, {count} are needed. Try: python3 step4.py {max(1, soft - 60)}")


def players(port, count):
    """All players in one loop as well: they arrive 100 at a time, wait for the last one, then play 3 moves each."""
    loop, here, tally = SocketLoop(), [], {"right": 0, "wrong": 0, "done": 0}
    dice = random.Random(1)

    def arrive():
        sock = socket.socket()
        sock.setblocking(False)
        # leave without a farewell, or the system keeps 2,000 closed connections for a while
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
        error = sock.connect_ex(("127.0.0.1", port))
        if error not in (0, errno.EINPROGRESS):
            sys.exit(f"no connection: {errno.errorcode.get(error, error)}")
        loop.watch(sock, READ, arrived)

    def listen(sock):
        try:
            return sock.recv(100)
        except OSError:
            return b""                        # the server has hung up

    def arrived(sock):                        # only the welcome says that the server has really let us in
        if listen(sock) != b"welcome\n":
            sys.exit("A player didn't get in. Is another copy of this program running? Then wait until it has ended.")
        loop.unwatch(sock)
        here.append(sock)
        if len(here) + 99 < count:
            arrive()
        if len(here) == count:
            for one in here:
                loop.later(dice.uniform(0, 0.3), play, one, 3)

    def play(sock, left):
        try:
            sock.send(b"e2e4\n")
        except OSError:
            sys.exit("the server has hung up")
        loop.watch(sock, READ, lambda sock: hear(sock, left))

    def hear(sock, left):
        words = listen(sock)
        if not words:
            sys.exit("the server has hung up")
        tally["right" if words == b"ok e2e4\n" else "wrong"] += 1
        loop.unwatch(sock)
        if left > 1:
            loop.later(dice.uniform(0, 0.3), play, sock, left - 1)
        else:
            tally["done"] += 1
            if tally["done"] == count:
                print(tally["right"], tally["wrong"], flush=True)
                for one in here:
                    one.close()

    for _ in range(min(100, count)):
        arrive()
    guard = loop.later(20, sys.exit, "the players gave up after 20 s")
    while tally["done"] < count:
        loop.collect()
        loop.run_round()
    guard.cancel()


if __name__ == "__main__":
    words = sys.argv[1:]
    if words[:1] == ["players"]:
        allow_files(int(words[2]) + 50)
        players(int(words[1]), int(words[2]))
        sys.exit()
    try:
        count = int(words[0]) if words else 2000
    except ValueError:
        count = 0
    if not 1 <= count <= 5000:
        sys.exit("How many players, from 1 to 5000?")
    allow_files(count + 50)
    loop = SocketLoop()
    hall = Hall(loop)
    child = subprocess.Popen([sys.executable, __file__, "players", str(hall.door.getsockname()[1]), str(count)],
                             stdout=subprocess.PIPE)
    atexit.register(child.kill)
    loop.later(25, sys.exit, "the evening was too long")

    def look():
        if child.poll():
            sys.exit("the players' process ended with an error")
        loop.later(0.5, look)
    look()
    began, worked = time.monotonic(), time.process_time()
    while hall.most < count or hall.boards:   # until all have come and all have left
        loop.collect()
        loop.run_round()
    took, worked = time.monotonic() - began, time.process_time() - worked
    right, wrong = child.communicate()[0].split()
    print(f"{hall.most:,} connections open at the same time, 1 thread")
    print(f"{hall.moves:,} moves arrived, {int(right):,} right answers, {int(wrong)} wrong")
    if "time" in words[1:]:
        print(f"{took:.2f} s, of which the loop worked {worked:.2f} s and slept {took - worked:.2f} s")
