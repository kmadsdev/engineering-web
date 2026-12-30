# What 20 cookies add to a page of 60 requests: HTTP/1.1, and HTTP/2 with its table of 4,096 bytes.
# Run: python3 cookie_bytes.py          The model: an HPACK sender (RFC 7541) without Huffman coding,
# which puts every cookie and every fixed field into the table, as Chromium does, and throws out the oldest first.
REQUESTS, COOKIES, TABLE = 60, 20, 4096
FIELDS = [(":authority", "dash.orchard.example"), ("user-agent", "u" * 116), ("accept", "a" * 70),
          ("accept-encoding", "gzip, deflate, br, zstd"), ("accept-language", "en-US,en;q=0.9"),
          ("referer", "https://dash.orchard.example/"), ("sec-fetch-site", "same-origin"),
          ("sec-fetch-mode", "no-cors"), ("sec-ch-ua", "b" * 65), ("sec-ch-ua-platform", '"macOS"')]


def number(value, bits):
    """bytes of an integer whose first byte has room for `bits` bits"""
    if value < 2 ** bits - 1:
        return 1
    size, value = 2, value - (2 ** bits - 1)
    while value >= 128:
        size, value = size + 1, value >> 7
    return size


def http2(pair):
    """bytes on the wire: all cookies in 60 requests, and the other fields"""
    cookies = [("cookie", f"c{i:02d}=" + "v" * (pair - 4)) for i in range(COOKIES)]
    table, used, sent = [], 0, {"cookie": 0, "other": 0}
    for _ in range(REQUESTS):
        for field in FIELDS + cookies:
            kind = "cookie" if field[0] == "cookie" else "other"
            if field in table:
                sent[kind] += number(62 + table.index(field), 7)            # one number: "the same as entry 71"
                continue
            sent[kind] += 1 + number(len(field[1]), 7) + len(field[1])      # the name has a fixed number
            size = len(field[0]) + len(field[1]) + 32
            while used + size > TABLE:
                old = table.pop()
                used -= len(old[0]) + len(old[1]) + 32
            table.insert(0, field)
            used += size
    return sent["cookie"], sent["other"]


def http1(pair):
    line = len("Cookie: ") + COOKIES * pair + (COOKIES - 1) * len("; ") + len("\r\n")
    return line, REQUESTS * line


def rows(pairs=(40, 60, 80, 100, 110, 120, 130, 140, 160, 200, 300, 400)):
    return [(pair, *http1(pair), *http2(pair)) for pair in pairs]


if __name__ == "__main__":
    print("one cookie  Cookie line   HTTP/1.1, 60 requests   HTTP/2, 60 requests   its other fields")
    for pair, line, old, new, other in rows():
        print(f"{pair:6d} B {line:11,d} B {old:19,d} B {new:19,d} B {other:16,d} B")
    fixed = sum(len(n) + len(v) + 32 for n, v in FIELDS)
    most = (TABLE - fixed) // COOKIES - len("cookie") - 32
    print(f"the other fields take {fixed} B of the table, so 20 cookies fit up to {most} B each")
    # by hand: 20 cookies of 100 B, first request literal (1 + 1 + 100 each), then 59 times 20 numbers of 1 byte
    assert http2(100)[0] == 20 * 102 + 59 * 20 * 1 == 3220
    assert http1(100)[1] == 60 * (8 + 2000 + 38 + 2) == 122_880
