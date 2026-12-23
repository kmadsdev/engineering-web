# Step 2: a larger machine. The shop stays as it is, only the number of seats changes. Run: python3 step2.py
import threading, time
from concurrent.futures import ThreadPoolExecutor
from step1 import Shop, click, serve

def rush(port, clicks=120, visitors=16):        # 16 visitors click as fast as they get answers
    start = time.perf_counter()
    with ThreadPoolExecutor(visitors) as crowd:
        list(crowd.map(lambda n: click(port, "GET", "/cart", f"v{n}"), range(clicks)))
    return clicks / (time.perf_counter() - start)

if __name__ == "__main__":
    for seats in (1, 2, 4):
        Shop.seats = threading.Semaphore(seats)
        print(f"seats: {seats}  {rush(serve(Shop)):4.0f} clicks/s, at most {seats / 0.020:.0f}")
