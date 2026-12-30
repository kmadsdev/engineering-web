# The limiter script that Stripe published for Redis, line by line in Python, with a dictionary instead of Redis.
# Run: python3 stripe.py          (what it decides)      python3 stripe.py bytes   (what a gateway sends to call it)
import math, sys

redis = {}

def request_rate_limiter(user, rate, capacity, now, requested=1):
    fill_time = capacity / rate
    ttl = math.floor(fill_time * 2)                        # seconds until Redis forgets both notes
    last_tokens, last_refreshed = redis.get(user, (capacity, 0))
    delta = max(0, now - last_refreshed)
    filled = min(capacity, last_tokens + delta * rate)
    allowed = filled >= requested
    new_tokens = filled - requested if allowed else filled
    if ttl <= 0:
        return "an error, because SETEX refuses 0 seconds"
    redis[user] = (new_tokens, now)                        # always my time, also when it's older than the note
    return allowed

def second(moments, rate=100, capacity=200):
    """Requests that pass at these moments. Like Stripe's sketch, the caller cuts its clock to whole seconds."""
    redis.clear()
    return [sum(request_rate_limiter("nell", rate, capacity, int(t)) for _ in range(ask)) for t, ask in moments]

def command(*words):
    return b"*%d\r\n" % len(words) + b"".join(b"$%d\r\n%s\r\n" % (len(w), w) for w in (str(w).encode() for w in words))

if __name__ == "__main__":
    if sys.argv[1:] == ["bytes"]:
        sha = "e0b1c2d3" * 5                               # a made-up name of 40 characters, as long as a real SHA-1
        sent = command("EVALSHA", sha, 2, "request_rate_limiter.shop_77.tokens",
                       "request_rate_limiter.shop_77.timestamp", 100, 200, 1782000000, 1)
        print(sent.decode().replace("\r\n", "\\r\\n\n"), end="")
        print(f"{len(sent)} bytes")
    else:
        a = second([(1000.0, 350)])
        b = second([(1000.999, 400), (1001.000, 400)])
        print("350 at once:                          ", a[0], "pass")
        print("400 at 0.999 s and 400 at 1.000 s:    ", b[0], "and", b[1], "pass, 1 ms apart")
        print("limit 100/s with a burst of 40:       ", request_rate_limiter("ben", 100, 40, 1000))
        assert a == [200] and b == [200, 100]
