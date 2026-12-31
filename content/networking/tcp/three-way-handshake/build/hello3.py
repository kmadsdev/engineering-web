# Steps 3 and 4: three messages, then a line that loses some of them.
# Run: python3 hello3.py
import random
import select
import socket
import time

random.seed(1994)
WAIT = 0.2                            # seconds before the first repetition, then doubled


class Side:
    def __init__(self, name, lose=()):
        self.name, self.lose = name, set(lose)      # lose: which of my messages vanish
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(("127.0.0.1", 0))
        self.state, self.sent, self.timer = "CLOSED", 0, None

    def log(self, text):
        print(f"  {time.monotonic() - start:4.2f} s  {self.name}  {text:<34} {self.state}")

    def say(self, text, to, wait=None):
        """Send. With `wait`, send again later unless an answer stops the timer."""
        self.sent += 1
        lost = self.sent in self.lose
        self.log(f"says {text}" + (" (lost)" if lost else ""))
        if not lost:
            self.sock.sendto(text.encode(), to)
        if wait:
            self.timer = (time.monotonic() + wait, text, to, wait * 2)     # next time twice as long

    def tick(self):
        if self.timer and time.monotonic() >= self.timer[0]:
            self.say(*self.timer[1:])


class Client(Side):
    def connect(self, to):
        self.number, self.state = random.randrange(10_000), "SYN-SENT"
        self.say(f"SYN {self.number}", to, WAIT)

    def read(self, text, sender):
        word, number, ack = text.split()
        if int(ack) != self.number + 1:             # an answer to something I didn't say
            return self.say(f"RST {ack}", sender)
        self.state, self.timer = "ESTABLISHED", None
        self.say(f"ACK {int(number) + 1}", sender)


class Server(Side):
    asked = None                                    # who said SYN, and with which number

    def draw(self):
        return random.randrange(10_000)

    def read(self, text, sender):
        word, number = text.split()
        if word == "SYN" and self.state != "ESTABLISHED":
            if self.asked != (sender, number):      # a repeated SYN gets the same number again
                self.asked, self.number = (sender, number), self.draw()
            self.state = "SYN-RECEIVED"
            self.say(f"SYN-ACK {self.number} {int(number) + 1}", sender, WAIT)
        elif word == "ACK" and int(number) == self.number + 1:
            self.state, self.timer = "ESTABLISHED", None
            self.log(f"got {text}")
        elif word == "RST":
            self.state, self.timer, self.asked = "LISTEN", None, None
            self.log(f"got {text}, forgets it")


def run(title, client, server, old=None, seconds=1.0):
    global start
    print(title)
    start, server.state = time.monotonic(), "LISTEN"
    there = server.sock.getsockname()
    if old:
        print(f"  0.00 s  network delivers an old {old}")
        client.sock.sendto(old.encode(), there)     # a copy that was late
    else:
        client.connect(there)
    while time.monotonic() - start < seconds:
        for sock in select.select([client.sock, server.sock], [], [], 0.01)[0]:
            text, sender = sock.recvfrom(100)
            (client if sock is client.sock else server).read(text.decode(), sender)
        client.tick()
        server.tick()
    print(f"  end: client {client.state}, server {server.state}")


if __name__ == "__main__":
    run("Step 3a: three messages", Client("client"), Server("server"), seconds=0.1)
    late = Client("client")
    late.number = 4711                              # what it really said last
    run("Step 3b: the old SYN 90 again", late, Server("server"), old="SYN 90", seconds=0.1)
    run("Step 4a: the first two SYNs are lost", Client("client", lose=[1, 2]), Server("server"))
    run("Step 4b: the ACK is lost", Client("client", lose=[2]), Server("server"))
