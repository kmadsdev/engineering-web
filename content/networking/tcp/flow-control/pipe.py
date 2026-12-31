# A real TCP connection inside this computer. The program at its end reads nothing for 3 seconds, then all of it.
# Run on a Mac: python3 pipe.py        (it reads the window from the kernel, with a call that only macOS has)
import socket
import struct
import sys
import threading
import time

PIECE, PIECES = 65_536, 32                             # 32 sends of 64 KiB = 2 MiB
RECEIVE, SEND = 262_144, 131_072                       # fixed buffers, so that nothing grows during the test
TCP_CONNECTION_INFO = 0x106

if sys.platform != "darwin":
    sys.exit("This program reads the window with a call of macOS. On Linux look at the same connection with: ss -tim")

listener = socket.socket()
listener.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, RECEIVE)
listener.bind(("127.0.0.1", 0))
listener.listen()
sender = socket.socket()
sender.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, SEND)
sender.connect(listener.getsockname())
receiver, _ = listener.accept()
start, done, longest = time.monotonic(), 0, 0


def send_all():
    global done, longest
    for _ in range(PIECES):
        before = time.monotonic()
        sender.sendall(bytes(PIECE))                   # an ordinary send: it comes back when the kernel has taken all
        longest = max(longest, time.monotonic() - before)
        done += 1


def row(what):
    raw = sender.getsockopt(socket.IPPROTO_TCP, TCP_CONNECTION_INFO, 200)
    segment, = struct.unpack_from("I", raw, 16)
    window, queued = struct.unpack_from("II", raw, 28)
    try:
        unread = len(receiver.recv(1 << 24, socket.MSG_PEEK | socket.MSG_DONTWAIT))
    except BlockingIOError:
        unread = 0
    print(f"{time.monotonic() - start:4.1f} s  {what:13} {done:4} {queued:12,} {window:12,} {unread:12,}")
    return segment, window, queued, unread


print(f"receive buffer: {RECEIVE:,} bytes asked for, {receiver.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF):,} given")
print("  time  the reader    sends  sender holds       window       unread")
row("sleeps")
thread = threading.Thread(target=send_all)
thread.start()
for _ in range(3):
    time.sleep(0.98)
    segment, window, queued, unread = row("sleeps")
assert window < segment and queued > 0 and done < PIECES
print(f"receive buffer now: {receiver.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF):,} bytes")
print(f"a segment here is {segment:,} bytes, the window {window:,}: the sender doesn't send such a crumb")
left, waking = PIECE * PIECES, time.monotonic()
while left:
    left -= len(receiver.recv(PIECE))
thread.join()
needed = time.monotonic() - waking
time.sleep(0.2)                                        # let the last ACKs arrive
row("has read all")
print(f"the longest send() stood still for {longest:.1f} s, the other end needed {needed * 1000:.0f} ms to read 2 MiB")
sender.close(), receiver.close(), listener.close()
