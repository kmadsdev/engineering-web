# One cart as a signed token and as an ID. Run: python3 coaster.py   or with: parts, sign
import base64, hashlib, hmac, json, sys
pack = lambda b: base64.urlsafe_b64encode(b).decode().rstrip("=")
def token(cart):
    head = b'{"alg":"HS256","typ":"JWT"}'
    body = json.dumps({"sub": "nadia", "cart": cart, "exp": 1798000000}, separators=(",", ":")).encode()
    text = pack(head) + "." + pack(body)
    return head, body, text + "." + pack(hmac.new(b"garden-key", text.encode(), hashlib.sha256).digest())
head, body, whole = token({"glass": 3, "bowl": 1})
if sys.argv[1:] == ["parts"]:
    for name, raw, part in zip(["header", "payload", "signature"], [head.decode(), body.decode(), "32 bytes of HMAC-SHA256"], whole.split(".")):
        print(f"{name:9} {len(part):3} characters  {part}\n          {raw}")
    print("whole    ", len(whole), "characters, with two dots")
elif sys.argv[1:] == ["sign"]:
    for text in ("3 + soup", "1 + soup"):
        print(text, "->", hmac.new(b"garden-key", text.encode(), hashlib.sha256).hexdigest()[:16], "...")
else:
    ident = 16 * 2                              # 16 bytes as hex digits
    print("lines in the cart   token   ID   token at 9,000 requests/s   ID")
    for n in (2, 10, 50, 200):
        cart = {"glass": 3, "bowl": 1} if n == 2 else {f"p{31007 + i}": 1 for i in range(n)}
        size = len(token(cart)[2])
        print(f"{n:17} {size:7} {ident:4}   {size * 9000 / 1e6:14.1f} MB/s   {ident * 9000 / 1e6:12.1f} MB/s" + ("   too big for a cookie" if size > 4090 else ""))
    # by hand: header 27 bytes -> 36 characters, signature 32 -> 43, two dots
    assert len(whole) == 36 + -(-len(body) * 4 // 3) + 43 + 2
