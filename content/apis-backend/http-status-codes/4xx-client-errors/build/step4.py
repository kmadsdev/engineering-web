# Step 4: the same words, but one answer comes later. Run: python3 step4.py
import time
import step1
from step1 import SHEETS, No, ask, exists, pace, rights, start, who

def two_questions(r):                                      # finds the order, then asks a second program who owns it
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet: raise No(404, "no-such-order")
    time.sleep(0.040)                                      # that program needs 40 ms
    if r.sheet["shop"] != r.shop: raise No(404, "no-such-order")

def fastest(port, order, tries=5):                         # noise only adds time, so the fastest try is the best one
    times = []
    for _ in range(tries):
        begin = time.perf_counter(); status, _, answer = ask(port, "GET", order, "key_curious")
        times.append(time.perf_counter() - begin)
    return status, answer["type"].rsplit("/", 1)[-1], min(times)

if __name__ == "__main__":
    port = start()
    for name, check in (("two questions", two_questions), ("one question", exists)):
        step1.READ[:] = [who, pace, check, rights]
        for order in ("ord_7Q2M9KX4", "ord_7Q2M9KX5"):
            status, words, best = fastest(port, order)
            print(f"{name:14} {order}  {status} {words}  {'more' if best > 0.040 else 'less'} than 40 ms")
