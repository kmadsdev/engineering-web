# The bytes of a lock in Redis. Run: python3 wire.py
def resp(*words): return b"*%d\r\n" % len(words) + b"".join(b"$%d\r\n%s\r\n" % (len(w), w) for w in (x.encode() for x in words))
def show(who, data): print(f"{who:6} {len(data):3} bytes  {data.decode().replace(chr(13) + chr(10), '|')}")
token = "9f3c61d27b04e8a5"
take = resp("SET", "lock:home:bestsellers", token, "NX", "PX", "3000")
assert len(take) == 4 + 9 + 28 + 23 + 8 + 8 + 10
show("Mia", take); show("Redis", b"+OK\r\n")
show("Theo", resp("SET", "lock:home:bestsellers", "11d0a6be5520c97f", "NX", "PX", "3000")); show("Redis", b"$-1\r\n")
show("Mia", resp("DELEX", "lock:home:bestsellers", "IFEQ", token)); show("Redis", b":1\r\n")
