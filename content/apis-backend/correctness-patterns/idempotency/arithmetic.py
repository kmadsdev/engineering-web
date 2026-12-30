# The arithmetic of ENG-14.63, also read by the graphs. Run: python3 arithmetic.py
import hashlib, json, time, uuid
DAY, FLOOR, USED = 2_000_000, 430.7, 549.3         # payments a day; bytes per record from size.sql: loaded once, after 21 days of use

def extra(lost, share_after=0.5, n=DAY):
    """Extra payments without a key, if the client repeats until it gets an answer.
    A payment needs 1 / (1 - lost) tries on average, and the share lost * share_after of them pays without an answer."""
    return n * lost * share_after / (1 - lost)

assert abs(extra(0.2, 0.5, 100) - 12.5) < 1e-9 and abs(extra(0.2, 1, 100) - 25) < 1e-9    # the rows worked by hand

def head(lines): return sum(len(x.encode()) + 2 for x in lines) + 2

BODY = '{"order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR"}'
REQUEST = ["POST /v1/payments HTTP/1.1", "Host: api.orchard.example", "Authorization: Bearer orchard-demo-key",
           "Idempotency-Key: \"5f0c7c1e-8d0b-4f0e-9a51-0b6f3f2f6a77\"", "Content-Type: application/json", f"Content-Length: {len(BODY)}"]
ANSWER = '{"id":"pay_3K8D2WQ7","order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR","status":"paid"}'

if __name__ == "__main__":
    n, space = DAY * 3652.5, 2**122
    print(f"keys in 10 years        {n:.4g}")
    print(f"P(any two equal)        {n * n / 2 / space:.1e}   = n^2 / (2 * 2^122)")
    print(f"same-millisecond pairs  {DAY**2 / 2 / 86.4e6:,.0f} a day   = n^2 / (2 * 86,400,000)")
    for days in (1, 7, 45): print(f"records for {days:>2} days     {DAY*days/1e6:>3.0f} M, {DAY*days*FLOOR/1e9:5.2f} GB")
    print(f"7 days, in use          {DAY*7*USED/1e9:5.2f} GB")
    for s in (0.8, 8): print(f"open transactions, bank answers in {s} s: {DAY / 86400 * s:.0f}")
    print("lost      extra payments a day   EUR a day   with key, 1 % of clients make new keys")
    for lost in (0.0001, 0.0005, 0.001, 0.005, 0.01):
        print(f"{lost:6.2%} {extra(lost):16,.0f} {extra(lost) * 129.90:18,.0f} {extra(lost) / 100:12,.0f}")
    for after in (0.1, 0.5, 0.9): print(f"0.10 % lost, {after:.0%} of them after the payment: {extra(0.001, after):,.0f} a day")
    print("3 tries per layer, 1 to 3 layers without a record between them:", *[3**k for k in range(1, 4)])
    print("request:", head(REQUEST), "+", len(BODY), "bytes, key line", len(REQUEST[3]) + 2, " answer body:", len(ANSWER))
    for body in (BODY, '{"amount":12990,"currency":"EUR","order":"ord_7Q2M9KX4"}', '{"order":"ord_7Q2M9KX4","amount":1299,"currency":"EUR"}'):
        canon = json.dumps(json.loads(body), sort_keys=True, separators=(",", ":"))
        h = [hashlib.sha256(("POST\n/v1/payments\n" + b).encode()).hexdigest()[:8] for b in (body, canon)]
        print("raw", h[0], " canonical", h[1], " ", body)
    for name in ("pay_3K8D2WQ7/capture", "pay_3K8D2WQ7/refund/1"):
        print("uuid5", uuid.uuid5(uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8"), "orchard.example/" + name), name)
    start, tried = time.perf_counter(), 0           # a card number whose first 6 and last 4 digits are known
    wanted = hashlib.sha256(b"4111119876541111").digest()
    for middle in range(10**6):
        tried += 1
        if hashlib.sha256(b"411111%06d1111" % middle).digest() == wanted: break
    print(f"card number found after {tried:,} hashes in {time.perf_counter() - start:.2f} s on one core")
