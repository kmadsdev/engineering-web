# Step 1: 200 readers, one missing value, and everybody asks the database
import threading, time

def crowd(read, n=200):
    """n readers at the same moment. Prints how many got an answer."""
    gate, waits = threading.Barrier(n), []
    def one():
        gate.wait()
        start = time.monotonic()
        try:
            read()
            waits.append(time.monotonic() - start)
        except TimeoutError:
            pass
    readers = [threading.Thread(target=one) for _ in range(n)]
    for r in readers: r.start()
    for r in readers: r.join()
    longest = f"longest wait {max(waits):.2f} s" if waits else ""
    print(f"{n} readers: {len(waits)} answered, {n - len(waits)} gave up", longest)

if __name__ == "__main__":
    cache, queries = {}, []

    def read():
        value = cache.get("home")            # look
        if value is None:
            queries.append(1)
            time.sleep(0.080)                # ask: a query of 80 ms
            value = cache["home"] = "top ten"    # store
        return value

    crowd(read)
    crowd(read)
    print("queries:", len(queries))
