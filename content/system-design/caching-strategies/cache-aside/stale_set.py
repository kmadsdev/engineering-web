# Cache-aside with a forced stale store. Run: python3 stale_set.py
# "cache" copies the rules of Redis SET, SET NX, SET IFEQ and DEL. Times are sleeps in ms, not measurements.
import threading, time, secrets
lock = threading.Lock()
def ms(n): time.sleep(n / 1000)
def put(key, val, nx=False, ifeq=None):          # SET key val [NX | IFEQ ifeq]
    with lock:
        if (nx and key in cache) or (ifeq is not None and cache.get(key) != ifeq): return False
        cache[key] = val; return True
def put_newer(key, val):                         # needs a script in Redis: IFEQ can't compare order
    with lock:
        if key in cache and cache[key][0] > val[0]: return False
        cache[key] = val; return True
def read(mode, db, start, pause):                # one shopper: miss, load, store after a pause
    ms(start); token = "lease:" + secrets.token_hex(4)
    if mode == "lease": put(K, token, nx=True)
    row = db[K]; ms(pause)                       # (version, price) as this reader saw it
    if mode == "plain": ok = put(K, row)
    if mode == "lease": ok = put(K, row, ifeq=token)
    if mode == "version": ok = put_newer(K, row)
    log.append(f"{row[1]} {'stored' if ok else 'refused'}")
def delete(mode):
    if mode == "version": put_newer(K, (8, None))  # a marker instead of an empty place
    else:
        with lock: cache.pop(K, None)
def write(mode, early):                          # commit at 20 ms, delete at 25, replica replays at 60
    ms(20)
    if early: delete(mode); ms(30)               # the mistake: delete at 20, commit at 50
    primary[K] = (8, 49); ms(5)
    if not early: delete(mode)
    ms(35); replica[K] = (8, 49)
K = "price:88121"
for title, source, start, pause in (("late store, primary", "primary", 0, 50), ("replica 40 ms behind", "replica", 35, 5),
                                     ("delete before commit", "primary", 30, 5)):
    for mode in ("plain", "lease", "version"):
        cache, log = {}, []; primary, replica = {K: (7, 59)}, {K: (7, 59)}
        a = threading.Thread(target=read, args=(mode, {"primary": primary, "replica": replica}[source], start, pause))
        b = threading.Thread(target=write, args=(mode, title.startswith("delete"))); a.start(); b.start(); a.join(); b.join()
        print(f"{title:21} {mode:8} reader: {log[0]:11} cache: {str(cache.get(K)):10} database: {primary[K]}")
