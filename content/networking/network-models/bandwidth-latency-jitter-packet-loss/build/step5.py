# Step 5: real datagrams. The road is now a line of 10 Mbit/s inside this computer, 20 ms long in each direction.
# Run: python3 step5.py 20      (so many packets fit into the buffer)
#      python3 step5.py 667 pings      (667 full packets are 1 MB. Shows some of the pings, too)
import heapq
import socket
import statistics
import sys
import threading
import time
from step2 import Lane

HOST, GAP, WAY = "127.0.0.1", 0.0012, 0.020     # 1500 bytes at 10 Mbit/s take 1.2 ms


def relay(inside, target, line, stop):
    """Takes datagrams, keeps each one until the Lane says that it arrives, then hands it on."""
    held, number = [], 0
    while not stop.is_set():
        inside.settimeout(max(0.0001, min(0.05, held[0][0] - time.perf_counter())) if held else 0.05)
        try:
            data, sender = inside.recvfrom(2048)
            arrival = line.send(time.perf_counter(), size=len(data) / 1500)
            if arrival:
                number += 1
                heapq.heappush(held, (arrival, number, data))
        except socket.timeout:
            pass
        while held and held[0][0] <= time.perf_counter():
            inside.sendto(heapq.heappop(held)[2], target)


def main(room, show):
    near, middle, far = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(3))
    for s in (near, middle, far):
        s.bind((HOST, 0))
    line, stop, uploading, rtts = Lane(GAP, WAY, room), threading.Event(), threading.Event(), {}

    def answer():                               # the far end sends each ping back, 20 ms later
        while not stop.is_set():
            data = far.recv(2048)
            if data[:4] == b"PING":
                threading.Timer(WAY, far.sendto, (data, near.getsockname())).start()

    def upload():                               # 11 Mbit/s into a line of 10
        begin, n = time.perf_counter(), 0
        while uploading.is_set():
            near.sendto(b"DATA" + bytes(1496), middle.getsockname())
            n += 1
            time.sleep(max(0.0, begin + n * GAP / 1.1 - time.perf_counter()))

    def listen():
        while not stop.is_set():
            data = near.recv(2048)
            rtts[int(data[4:8])] = (time.perf_counter() - float(data[8:])) * 1000

    threading.Thread(target=relay, args=(middle, far.getsockname(), line, stop), daemon=True).start()
    for job in (answer, listen):
        threading.Thread(target=job, daemon=True).start()
    for n in range(40):
        if n == 20:
            uploading.set()
            threading.Thread(target=upload, daemon=True).start()
        near.sendto((b"PING%04d%.6f" % (n, time.perf_counter())).ljust(64), middle.getsockname())
        time.sleep(0.2)
    uploading.clear()
    time.sleep(1.2)
    stop.set()
    for n in (0, 1, 2, 24, 29, 34, 39) if show else ():
        print(f"64 bytes from far: seq={n} time={rtts[n]:.1f} ms" if n in rtts else f"no answer for seq {n}")
    for name, part in (("quiet", range(20)), ("upload", range(20, 40))):
        got = [rtts[n] for n in part if n in rtts]
        print(f"{name}: 20 sent, {len(got)} received, {1 - len(got) / 20:.0%} loss, min/avg/max/mdev = "
              f"{min(got):.1f}/{statistics.mean(got):.1f}/{max(got):.1f}/{statistics.pstdev(got):.1f} ms")


if __name__ == "__main__":
    if len(sys.argv) < 2 or not sys.argv[1].isdecimal() or not 1 <= int(sys.argv[1]) <= 5000 or sys.argv[2:] not in ([], ["pings"]):
        sys.exit("Say how many packets fit into the buffer, 1 to 5000, and perhaps pings: python3 step5.py 667 pings")
    main(int(sys.argv[1]), "pings" in sys.argv)
