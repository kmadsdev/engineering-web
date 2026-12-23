# A rolling deploy with four waiters and 400 carts. Run: python3 deploy.py head   or   python3 deploy.py board
import os, sys, tempfile, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import ask, go_home, hire, order

mode, build = sys.argv[1], sys.path[0]
with tempfile.TemporaryDirectory() as folder:
    args = [os.path.join(build, "step1.py")] if mode == "head" else [os.path.join(build, "step3.py"), os.path.join(folder, "board.db")]
    waiters = [hire(*args) for _ in range(4)]
    guests = [(n % 4, order(waiters[n % 4])[1]) for n in range(400)]        # each guest stays with one waiter
    has = lambda guest: bool(ask(waiters[guest[0]], "GET", "/", guest[1])[0])
    begin = time.perf_counter()
    ms = lambda: (time.perf_counter() - begin) * 1000
    for n in range(4):
        old, waiters[n] = waiters[n], hire(*args)                           # first the new one, then the switch
        ready = ms(); go_home(old); gone = ms()
        print(f"waiter {n + 1}: new one ready at {ready:4.0f} ms, old one gone at {gone:4.0f} ms, "
              f"Nadia's cart {'is there' if has(guests[0]) else 'is EMPTY'}")
    print(f"{mode}: {sum(map(has, guests))} of 400 carts left")
    for waiter in waiters: go_home(waiter)
