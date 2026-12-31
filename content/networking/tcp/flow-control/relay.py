# A proxy between a fast server and a phone that doesn't read. Real connections inside this computer.
# Run: python3 relay.py greedy        (reads whatever it can get)
#      python3 relay.py careful       (reads the next piece only when it has got rid of the last one)
import selectors
import socket
import sys
import time

TOTAL, PIECE = 64 << 20, 65_536                        # the answer: 64 MiB
QUIET = 0.5                                            # nothing has moved for so long: everything stands still


def connection():
    with socket.create_server(("127.0.0.1", 0)) as listener:
        for option in (socket.SO_RCVBUF, socket.SO_SNDBUF):
            listener.setsockopt(socket.SOL_SOCKET, option, 262_144)
        near = socket.create_connection(listener.getsockname())
        far, _ = listener.accept()
    near.setblocking(False), far.setblocking(False)
    return near, far


def relay(limit):
    """The proxy reads from the server only while it holds fewer than `limit` bytes."""
    server, back = connection()                        # server -> proxy
    front, phone = connection()                        # proxy -> phone
    written = passed = most = got = 0
    held, awake, moved = bytearray(), False, time.monotonic()
    while got < TOTAL:
        step = 0
        try:
            if written < TOTAL:
                n = server.send(bytes(min(PIECE, TOTAL - written)))
                written, step = written + n, step + n
        except BlockingIOError:
            pass                                       # the kernel's buffers are full: the server has to wait
        try:
            if len(held) < limit:
                piece = back.recv(PIECE)
                held += piece
                step += len(piece)
        except BlockingIOError:
            pass
        most = max(most, len(held))
        try:
            if held:
                n = front.send(held[:PIECE])
                del held[:n]
                passed, step = passed + n, step + n
        except BlockingIOError:
            pass
        if awake:
            try:
                n = len(phone.recv(PIECE))
                got, step = got + n, step + n
            except BlockingIOError:
                pass
        if step:
            moved = time.monotonic()
        elif not awake and time.monotonic() - moved > QUIET:
            print(f"the phone has read nothing. The server got rid of {written / 2**20:.1f} MiB, "
                  f"and {len(held) / 2**20:.1f} MiB of it lie in the proxy's memory")
            awake = True
        else:
            time.sleep(0.001)
    for s in (server, back, front, phone):
        s.close()
    print(f"the phone has all {got >> 20} MiB. The proxy held at most {most / 2**20:.1f} MiB")
    return most


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) == 2 else ""
    if kind not in ("greedy", "careful"):
        sys.exit("Say greedy or careful.")
    most = relay(TOTAL if kind == "greedy" else PIECE)
    assert most > 60 << 20 if kind == "greedy" else most < 2 * PIECE
