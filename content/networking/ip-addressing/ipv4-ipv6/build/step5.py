# Step 5: a limit of 10 requests a minute. Per what? All requests here fall into one minute.
# Run: python3 step5.py
from collections import Counter
from step1 import read, show

def whole(text):
    return [(read(text), 10)]

def by64(text):                                 # looks right, and isn't
    version, n = read(text)
    return [((version, n >> 64 if version == 6 else n), 10)]

def careful(text):
    version, n = read(text)
    if version == 6 and n >> 32 == 0xffff:      # ::ffff:192.0.2.10 is an IPv4 client
        version, n = 4, n & 0xffffffff
    if version == 4:
        return [((4, n), 10)]
    return [(("/64", n >> 64), 10), (("/48", n >> 80), 500)]

def passed(rule, requests):
    count, good = Counter(), 0
    for text in requests:
        limits = rule(text)
        if all(count[key] < limit for key, limit in limits):
            count.update(key for key, _ in limits)
            good += 1
    return good

HOME = read("2001:db8:20:100::")[1]             # a home with 256 networks, 2001:db8:20:100::/56
CROWDS = {
    "1 attacker, new address each time": [show(6, HOME + i) for i in range(1, 1001)],
    "1 attacker, 256 networks": [show(6, HOME + (i % 256 << 64) + i) for i in range(1000)],
    "30 guests in one cafe": [show(6, HOME + i) for i in range(30)],
    "256 homes of one provider": [show(6, read("2001:db8:30::1")[1] + (i << 72)) for i in range(256)],
    "300 customers with IPv4": ["::ffff:198.51.%d.%d" % (100 + i // 200, i % 200) for i in range(300)]}

if __name__ == "__main__":
    print("%-34s %8s %8s %8s %8s" % ("let through", "sent", "address", "/64", "careful"))
    for name, requests in CROWDS.items():
        print("%-34s %8d %8d %8d %8d" % (name, len(requests), *(passed(r, requests) for r in (whole, by64, careful))))
