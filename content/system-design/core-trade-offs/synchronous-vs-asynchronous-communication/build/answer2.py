# Exercise 2: "we'll call you". The shop signs a message, and the receiver checks it before it believes anything.
import hashlib, hmac, json

SECRET = b"whsec_opticians_only"                                   # both sides know it, nobody else

def sign(sent_at, body): return hmac.new(SECRET, f"{sent_at}.".encode() + body, hashlib.sha256).hexdigest()

def receive(header, body, now, seen):
    parts = dict(p.split("=") for p in header.split(","))
    if not hmac.compare_digest(sign(parts["t"], body), parts["v1"]): return "400 wrong signature"
    if abs(now - int(parts["t"])) > 300: return "400 older than 5 minutes"
    event = json.loads(body)["id"]
    if event in seen: return "200 known already"
    seen.add(event)                                                # a real receiver writes it into its book here
    return "200 written down"

body = b'{"id":"evt_1","type":"receipt.sent","data":{"order":7001}}'
header, seen = f"t=1798000000,v1={sign(1798000000, body)}", set()
print(f"POST /hooks HTTP/1.1\nHost: hanna.example\nContent-Type: application/json\nContent-Length: {len(body)}\n"
      f"Shop-Signature: {header}\n\n{body.decode()}\n")
print("first delivery     ", receive(header, body, 1798000002, seen))
print("the same again     ", receive(header, body, 1798000060, seen))
print("7001 made into 7002", receive(header, body.replace(b"7001", b"7002"), 1798000002, seen))
print("replayed next day  ", receive(header, body, 1798086400, seen))
