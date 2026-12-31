# Steps 1 and 2: a connection with two messages, and how an old message breaks it.
# Run: python3 hello2.py
import random
import socket

random.seed(1994)                     # the same numbers as on the page
client, server = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
for sock in (client, server):
    sock.bind(("127.0.0.1", 0))
    sock.settimeout(1)
opened = []                           # what the server believes


def server_reads_one():
    text, sender = server.recvfrom(100)
    word, number = text.decode().split()
    mine = random.randrange(10_000)
    opened.append(int(number))        # two messages: open at once
    server.sendto(f"YES {mine} {int(number) + 1}".encode(), sender)
    print(f"  server  got {word} {number}, says YES {mine} {int(number) + 1}: OPEN")


print("Step 1: two messages")
mine = random.randrange(10_000)
client.sendto(f"HELLO {mine}".encode(), server.getsockname())
print(f"  client  says HELLO {mine}")
server_reads_one()
print(f"  client  got {client.recv(100).decode()}: OPEN")

print("Step 2: an old HELLO comes out of the network")
client.sendto(b"HELLO 90", server.getsockname())     # the client didn't mean to send this
server_reads_one()
print(f"  client  got {client.recv(100).decode()}: not from now, and no word to say so")
print(f"  server believes in {len(opened)} connections: {opened}. The client has 1.")
