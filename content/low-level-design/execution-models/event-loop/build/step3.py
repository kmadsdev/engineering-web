# Step 3: sockets. The loop sleeps in the kernel, and wakes up for a hand or for the time.
# Run: python3 step3.py
import selectors
import socket
from step2 import TimerLoop
from step1 import Entry

READ, WRITE = selectors.EVENT_READ, selectors.EVENT_WRITE


class SocketLoop(TimerLoop):
    def __init__(self):
        super().__init__()
        self.selector = selectors.DefaultSelector()      # kqueue on a Mac, epoll on Linux

    def watch(self, sock, events, job):
        self.unwatch(sock)
        self.selector.register(sock, events, Entry(job, (sock,)))

    def unwatch(self, sock):
        if sock in self.selector.get_map():
            self.selector.unregister(sock).data.cancel()  # also if it already stands in the queue

    def alive(self):
        return super().alive() or bool(self.selector.get_map())

    def sleep(self, pause):
        if pause is None and not self.selector.get_map():
            return                                        # nobody is left who could call
        for key, _ in self.selector.select(pause):
            self.ready.append(key.data)


if __name__ == "__main__":
    loop = SocketLoop()
    door = socket.create_server(("127.0.0.1", 0))         # port 0: the system picks a free one
    player = socket.create_connection(door.getsockname())
    master, _ = door.accept()

    def move(sock):
        print("master hears", sock.recv(100))
        sock.sendall(b"e7e5\n")
        loop.unwatch(sock)

    def answer(sock):
        print("player hears", sock.recv(100))
        loop.unwatch(sock)

    loop.watch(master, READ, move)
    loop.watch(player, READ, answer)
    loop.later(0.02, player.sendall, b"e2e4\n")           # the player thinks for 20 ms
    loop.run()
    print("nothing left to wait for, so the loop ends")
