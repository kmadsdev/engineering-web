# Answers to exercises 3 and 4, with the classes of step 3.
# Run: python3 answers.py
import socket
import time

import hello3

hello3.run("Exercise 3: the server's first message is lost", hello3.Client("client"), hello3.Server("server", lose=[1]))


class Counting(hello3.Server):
    last = 1000                              # shared by all connections, as in x-terminal

    def draw(self):
        Counting.last += 128
        return Counting.last


def send(sock, text):
    print(f"        {'attacker' if sock is attacker else 'forged  '} says {text}")
    sock.sendto(text.encode(), server.sock.getsockname())
    server.read(*(lambda text, sender: (text.decode(), sender))(*server.sock.recvfrom(100)))


print("Exercise 4: a blind handshake against a counter")
hello3.start, server = time.monotonic(), Counting("server")
server.state = "LISTEN"
attacker, forged = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
send(attacker, "SYN 1")
n = int(attacker.recv(100).split()[1])       # the only answer that the attacker reads
send(attacker, "RST 2")                      # cancelled, so the server listens again
send(forged, "SYN 5")                        # the answer goes to `forged`, nobody reads it
send(forged, f"ACK {n + 128 + 1}")
print("  the server is", server.state)
