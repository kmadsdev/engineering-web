# Four experiments on 127.0.0.1, without root. macOS only (TCP_CONNECTION_INFO).
# Run: python3 loopback.py          takes about 95 seconds
import errno
import socket
import struct
import time

LOCAL = "127.0.0.1"
SYN_SENT, ESTABLISHED = 2, 4


def info(sock):                              # state, retransmission timer in ms
    data = sock.getsockopt(socket.IPPROTO_TCP, 0x106, 512)
    return data[0], struct.unpack_from("<I", data, 12)[0]


def abilities(sock):                         # what the two SYNs agreed on
    data = sock.getsockopt(socket.IPPROTO_TCP, 0x106, 512)
    bits, segment = struct.unpack_from("<I", data, 4)[0], struct.unpack_from("<I", data, 16)[0]
    names = [name for bit, name in ((1, "timestamps"), (2, "SACK"), (4, "window scale")) if bits & bit]
    return f"{', '.join(names)} {data[1]} and {data[2]}, {segment} bytes per segment"


def bound(address=(LOCAL, 0), backlog=None):
    sock = socket.socket()
    sock.bind(address)
    if backlog is not None:
        sock.listen(backlog)
    return sock


def watch(sock, limit, at=None, action=None):
    """Print each change of the timer until the attempt ends."""
    start, last = time.time(), None
    while time.time() - start < limit:
        now, state = time.time() - start, info(sock)
        if at is not None and now > at:
            action()
            print(f"    {now:6.3f} s  accept() frees a place")
            at = None
        if state != last:
            text = f"next SYN in {state[1]} ms" if state[0] == SYN_SENT else "connected"
            if state[0] == 0:
                text = errno.errorcode[sock.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)]
            print(f"    {now:6.3f} s  {text}")
            last = state
        if state[0] in (0, ESTABLISHED):
            return
        time.sleep(0.001)


print("1. A thousand connects, then one to a closed port")
server, times = bound(backlog=128), []
for _ in range(1000):
    start = time.perf_counter()
    client = socket.create_connection(server.getsockname())
    times.append((time.perf_counter() - start) * 1e6)
    agreed = abilities(client)
    server.accept()[0].close()
    client.close()
times.sort()
print("    median %.0f us, 99th percentile %.0f us, slowest %.0f us"
      % (times[500], times[990], times[999]))
print("    the last one agreed on:", agreed)
target = server.getsockname()
server.close()
start = time.perf_counter()
code = socket.socket().connect_ex(target)
print("    closed port: %s after %.0f us"
      % (errno.errorcode[code], (time.perf_counter() - start) * 1e6))

print("2. Backlog of 1, already full. The server accepts after 2.5 s")
server = bound(backlog=1)
first = socket.create_connection(server.getsockname())
time.sleep(0.05)
second = socket.socket()
second.setblocking(False)
second.connect_ex(server.getsockname())
kept = []
watch(second, 10, 2.5, lambda: kept.append(server.accept()))

print("3. Two sockets connect to each other, nobody listens")
done = 0
for _ in range(300):
    a, b = bound(), bound()
    a.setblocking(False), b.setblocking(False)
    a.connect_ex(b.getsockname()), b.connect_ex(a.getsockname())
    time.sleep(0.002)
    done += info(a)[0] == info(b)[0] == ESTABLISHED
    a.close(), b.close()
print(f"    {done} of 300 pairs connected")

print("4. An address that never answers (127.0.0.2)")
lost = socket.socket()
lost.setblocking(False)
lost.connect_ex(("127.0.0.2", 9))
watch(lost, 90)
