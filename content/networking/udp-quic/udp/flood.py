# Loss in a slow reader at rising rates, over loopback. Run: python3 flood.py (about 25 s, on a quiet computer)
import socket
import subprocess
import sys
import time

WORK, SECONDS, SIZE = 50e-6, 1.0, 1200                      # the reader works 50 µs on each datagram
RATES = (5_000, 10_000, 15_000, 18_000, 20_000, 25_000, 30_000, 40_000)
BUFFERS = (100_000, 4_000_000)


def send(port, rate):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("127.0.0.1", port))
    data, start, n = bytes(SIZE), time.perf_counter(), 0
    while (now := time.perf_counter() - start) < SECONDS:
        while n < now * rate:                               # keeps to the plan, and catches up after a hiccup
            n += s.send(data) == SIZE
    print(n, time.perf_counter() - start)


def one(rate, buffer):
    r = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    r.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, buffer)
    r.bind(("127.0.0.1", 0))
    r.settimeout(5)
    child = subprocess.Popen([sys.executable, __file__, "send", str(r.getsockname()[1]), str(rate)], stdout=subprocess.PIPE, text=True)
    try:
        got, first = 0, None
        while True:
            try:
                r.recv(2048)
            except socket.timeout:
                break
            done = time.perf_counter()
            first = first or done
            r.settimeout(0.3)
            got += 1
            while time.perf_counter() - done < WORK:
                pass
            last = time.perf_counter()
        sent, seconds = child.communicate(timeout=10)[0].split()
        return int(sent), got, got / (last - first), float(seconds)
    finally:
        child.kill()


if sys.argv[1:2] == ["send"]:
    send(int(sys.argv[2]), int(sys.argv[3]))
elif __name__ == "__main__":
    runs = {(b, r): one(r, b) for b in BUFFERS for r in RATES}
    pace = max(x[2] for x in runs.values())                 # datagrams per second that the reader manages
    print(f"the reader manages {pace:,.0f} datagrams a second")
    print("buffer in bytes  sent per second  lost  by hand")
    for (buffer, rate), (sent, got, _, seconds) in runs.items():
        hold = buffer // (SIZE + 32)                        # macOS charges 32 bytes more than the payload
        hand = max(0.0, 1 - (pace * seconds + hold) / sent)
        print(f"{buffer:15} {sent / seconds:16,.0f} {1 - got / sent:6.1%} {hand:7.1%}")
