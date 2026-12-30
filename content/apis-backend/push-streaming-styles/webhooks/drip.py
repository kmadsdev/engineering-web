"""A time limit that isn't one. A shop sends its answer one letter every 0.1 s. Run: python3 drip.py"""
import os, socket, sys, threading, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import EVENT, post
import step6
ANSWER = b"HTTP/1.1 200 OK\r\nContent-Length: 0\r\n\r\n"

def shop(family, host):
    door = socket.socket(family); door.bind((host, 0)); door.listen(5)
    def serve():
        while True:
            line, _ = door.accept()
            try:
                line.recv(65536)
                for letter in ANSWER: line.sendall(bytes([letter])); time.sleep(0.1)
            except OSError: pass
            line.close()
    threading.Thread(target=serve, daemon=True).start()
    return door.getsockname()[1]

if __name__ == "__main__":
    print(f"The answer has {len(ANSWER)} letters, one every 0.1 s. Both callers have a limit of 0.5 s.")
    a, b = shop(socket.AF_INET, "127.0.0.1"), shop(socket.AF_INET6, "::1")
    start = time.monotonic(); heard = post(f"http://127.0.0.1:{a}/", EVENT); t1 = time.monotonic() - start
    step6.NAMES["slow.example"] = ["::1"]
    start = time.monotonic(); heard2 = step6.safe_post(f"http://slow.example:{b}/", EVENT); t2 = time.monotonic() - start
    print(f"Limit of the library (step 1):   heard {heard} after {t1:.0f} s")
    print(f"One clock for the whole call:    heard {heard2} after {t2:.1f} s")
    step6.lookup = lambda name: time.sleep(3) or "::1"
    start = time.monotonic(); heard3 = step6.safe_post(f"http://slow.example:{b}/", EVENT); t3 = time.monotonic() - start
    print(f"The same, and the name server needs 3 s: heard {heard3} after {t3:.1f} s")
    assert t1 > 3 and t2 < 0.7 and t3 < 0.7
