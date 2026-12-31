# Why a quiet ping of step5.py takes longer than 40 ms: how late does this computer wake a program up?
# Run: python3 late.py
import socket
import statistics
import threading
import time

WAY = 0.020                                 # s, one direction in step5.py


def timer():
    """ms that a threading.Timer rings too late. It stands for the way back."""
    rung, begin = threading.Event(), time.perf_counter()
    threading.Timer(WAY, rung.set).start()
    rung.wait()
    return (time.perf_counter() - begin - WAY) * 1000


def relay():
    """ms that a socket waits too long. The relay sleeps like this until a packet is due."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as box:
        box.bind(("127.0.0.1", 0))
        box.settimeout(WAY)
        begin = time.perf_counter()
        try:
            box.recvfrom(10)
        except socket.timeout:
            return (time.perf_counter() - begin - WAY) * 1000


if __name__ == "__main__":
    for name, job in (("timer for the way back", timer), ("relay for the way there", relay)):
        late = [job() for _ in range(100)]
        print(f"{name}: set for 20 ms, late by {statistics.median(late):.1f} ms (median of 100)")
