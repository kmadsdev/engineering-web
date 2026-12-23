import threading, time

SEEN, LOCK, PATIENCE = {}, threading.Lock(), 0.5                # seconds until "working" is given up

def claim(key):                                                 # may I do the work?
    with LOCK:                                                  # look and write are one step
        state, since = SEEN.get(key, (None, 0))
        if state == "done" or (state == "working" and time.monotonic() - since < PATIENCE):
            return False
        SEEN[key] = ("working", time.monotonic())
        return True

if __name__ == "__main__":
    print("first try: ", claim("order-7731"), "(and now it dies)")
    print("at once:   ", claim("order-7731"))
    time.sleep(0.6)
    print("later:     ", claim("order-7731"))
    SEEN["order-7731"] = ("done", 0)
    print("after done:", claim("order-7731"))
