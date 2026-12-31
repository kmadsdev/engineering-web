# Sends datagrams to a program that doesn't read, then counts what survived (macOS). Run: python3 vanish.py
import errno, platform, socket, subprocess, time

def udp():
    return socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

SPACE = int(subprocess.check_output(["sysctl", "-n", "net.inet.udp.recvspace"]))
ADDRESS = 16                                    # sockaddr_in, stored next to every datagram
print("macOS", platform.mac_ver()[0], "receive space", SPACE, "bytes")

print("payload  sent  accepted by send  by hand  received")
for size in (1200, 200, 36):
    receiver, sender = udp(), udp()
    receiver.bind(("127.0.0.1", 0))
    accepted = sum(sender.sendto(bytes(size), receiver.getsockname()) == size for _ in range(5000))
    time.sleep(0.2)                             # everything has arrived or is lost
    receiver.setblocking(False)
    received = 0
    try:
        while receiver.recv(65535):
            received += 1
    except BlockingIOError:
        pass
    print(f"{size:7} {5000:5} {accepted:17} {min(5000, SPACE // (size + ADDRESS)):8} {received:9}")

def attempt(label, call):
    try:
        print(label, "accepted", call())
    except OSError as e:
        print(label, errno.errorcode[e.errno])
    time.sleep(0.2)                             # time for an ICMP message to come back

attempt("send of 9216 bytes:", lambda: udp().sendto(bytes(9216), ("127.0.0.1", 9)))
attempt("send of 9217 bytes:", lambda: udp().sendto(bytes(9217), ("127.0.0.1", 9)))
free = udp()
free.bind(("127.0.0.1", 0))                     # take a free port, then close it again
port = free.getsockname()
free.close()
plain, connected = udp(), udp()
connected.connect(port)
for n in (1, 2, 3):
    attempt(f"closed port, plain socket, send {n}:", lambda: plain.sendto(b"hello", port))
for n in (1, 2, 3):
    attempt(f"closed port, connected socket, send {n}:", lambda: connected.send(b"hello"))
