# An empty bucket at 100 tokens/s, and a program that asks again every few ms. Run: python3 rounding.py

def run(every_ms, way, seconds=10):
    tokens, last, passed = 0, 0, 0
    for i in range(1, int(seconds * 1000 / every_ms) + 1):
        now = i * every_ms                                 # ms
        if way == "whole":                                 # drops the part of a token, but writes the new time
            tokens, last = tokens + int((now - last) * 100 / 1000), now
        elif way == "float":
            tokens, last = tokens + (now - last) * 100 / 1000, now
        else:                                              # whole nanoseconds of saved time: 10 ms = 1 token
            tokens, last = tokens + (now - last) * 1_000_000, now
        price = 10_000_000 if way == "ns" else 1
        if tokens >= price:
            tokens -= price
            passed += 1
    return passed

print("asks every    whole tokens    floating point    whole nanoseconds    allowed")
for every in 1, 5, 9, 12, 19, 25:
    asks = 10_000 // every
    fair = min(asks, asks * every // 10)                   # one token per 10 ms, and at most one per question
    print(f"{every:7} ms{run(every, 'whole'):16}{run(every, 'float'):18}{run(every, 'ns'):21}{fair:11}")
total = 0
for _ in range(10): total += 0.1
print("ten times 0.1 =", total)
