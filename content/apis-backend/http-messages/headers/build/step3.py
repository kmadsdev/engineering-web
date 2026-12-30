# Step 3: a front that unpacks the tags and writes new ones. Run: python3 step3.py
from step1 import Bad, read_head, values
from step2 import HIDDEN, TWO_HOSTS, TWO_LENGTHS

ONCE = {"host", "content-length", "transfer-encoding", "authorization"}            # twice is an error
THIS_HOP = {"connection", "keep-alive", "proxy-connection", "te", "transfer-encoding", "upgrade"}
OURS = {"orchard-account", "x-request-id"}                                         # only our gateway may write these

def forward(raw_head, body, peer, me, write=()):
    """The head for the next machine: refuse, remove, then add. `write` holds the fields that this machine vouches for."""
    start, fields = read_head(raw_head)
    for name in ONCE:
        if len(values(fields, name)) > 1:
            raise Bad(f"400 {name} twice")
    if len(values(fields, "host")) != 1 or values(fields, "transfer-encoding"):
        raise Bad("400 no host, or a body in pieces (this small front can't read those)")
    named = {n.strip().lower() for v in values(fields, "connection") for n in v.split(",")}
    if named & ONCE:
        raise Bad("400 Connection names a field that everybody needs")
    gone = THIS_HOP | named
    kept = [(n, v) for n, v in fields if n not in gone | OURS and "_" not in n and n != "content-length"]
    path = {n: ", ".join(values(kept, n) + [new]) for n, new in (("x-forwarded-for", peer), ("via", "1.1 " + me))}
    kept = [(n, v) for n, v in kept if n not in path] + list(path.items()) + list(write)
    if body:
        kept.append(("content-length", str(len(body))))                            # counted here, never copied
    return start + "\r\n" + "".join(f"{n}: {v}\r\n" for n, v in kept) + "\r\n"

if __name__ == "__main__":
    for name, raw in (("two hosts", TWO_HOSTS), ("two lengths", TWO_LENGTHS)):
        head, _, body = raw.partition(b"\r\n\r\n")
        try:
            print(forward(head, body, "198.51.100.7", "cdn"))
        except Bad as why:
            print(f"{name:12}: {why}")
    tricks = ("GET /orders HTTP/1.1\r\nHost: shop.example\r\nConnection: close, X-Forwarded-For\r\nX-Forwarded-For: 192.0.2.66\r\n"
              "Orchard-Account: acct_1ADMIN00\r\nOrchard_Account: acct_1ADMIN00")
    out = forward(tricks.encode(), b"", "198.51.100.7", "cdn", [("orchard-account", "acct_9BRUNO77")])
    print(out.strip())
    assert "ADMIN" not in out and "198.51.100.7" in out
    try:
        forward(b"POST /note HTTP/1.1\r\nHost: shop.example\r\nConnection: Content-Length\r\nContent-Length: 5", b"hello", "198.51.100.7", "cdn")
    except Bad as why:
        print("hidden length:", why)
