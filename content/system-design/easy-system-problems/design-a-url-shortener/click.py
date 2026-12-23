# One click in milliseconds, the busy link, and the rival who counts. Run: python3 click.py
import random, sys

EDGE, ORIGIN, INNER, LOOK = 15, 45, 30, 1    # round trips phone-edge, phone-Frankfurt, edge-Frankfurt; work at the origin

def way(trip, extra=0):                      # name lookup, TCP, TLS 1.3, question and answer
    t, rows = 0, []
    for what, ms in (("name -> address", EDGE), ("TCP", trip), ("TLS", trip), ("GET -> answer", trip + extra)):
        rows.append((t, t + ms, what))
        t += ms
    return t, rows

ASK = "GET /k3Xp9aQ HTTP/1.1\r\nHost: curto.example\r\n\r\n"
TELL = ("HTTP/1.1 302 Found\r\nDate: Wed, 23 Dec 2026 20:14:07 GMT\r\nLocation: https://example.com/final\r\n"
        "Cache-Control: private, max-age=0\r\nCDN-Cache-Control: max-age=60\r\nContent-Length: 0\r\n\r\n")

def show(text):                              # every line with its bytes, the two at the line end included
    for line in text.split("\r\n")[:-1]:
        print(f"{len(line) + 2:4} bytes  {line}")
    print(f"{len(text):4} bytes in all\n")

if sys.argv[1:] == ["bytes"]:
    show(ASK)
    show(TELL)
    sys.exit()

if __name__ == "__main__":
    hit, rows = way(EDGE)
    for a, b, what in rows:
        print(f"{a:4} to {b:3} ms  curto.example  {what}")
    page, rows = way(ORIGIN)
    for a, b, what in rows:
        print(f"{hit + a:4} to {hit + b:3} ms  example.com    {what}")
    miss, far = way(EDGE, INNER + LOOK)[0], way(ORIGIN, LOOK)[0]
    print(f"the detour costs {hit} ms from the edge, {miss} ms if the edge has to ask, {far} ms without an edge, 0 ms from the phone's memory")
    assert (hit, miss, far, page) == (60, 91, 151, 150)

    clicks, flush = 4_000_000 / 3600, 1.67   # one link in one hour; mean of a flush in ms
    print(f"busy link: {clicks:,.0f} clicks/s, one row takes {1000 / flush:.0f} commits/s, the line grows by {clicks - 1000 / flush:.0f}/s")
    answer = 300 + 100                       # bytes: head of the 302, and the packets around it
    print(f"1,000 M answers of {answer} bytes: {1e9 * answer / 1e12:.1f} TB a day, {34_722 * answer * 8 / 1e6:.0f} Mbit/s at the peak")

    boxes = [118, 305, 467, 590, 812]        # box numbers seen on letters
    print(f"boxes: largest {max(boxes)} + {max(boxes)} / {len(boxes)} - 1 = {max(boxes) + max(boxes) / len(boxes) - 1:.0f}")
    truth, rng, errors = 18_260_734_648, random.Random(3), []
    for _ in range(2000):
        m = max(rng.randint(1, truth) for _ in range(20))
        errors.append(abs(m + m / 20 - 1 - truth) / truth)
    errors.sort()
    print(f"20 names of a readable counter: the estimate is off by {errors[1000]:.1%} in the middle case, by {errors[1900]:.0%} in 1 of 20")
