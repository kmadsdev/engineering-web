# Step 2: the cart is on the coaster, in the browser, and it's signed. Run: python3 step2.py
import base64, hashlib, hmac, json, sys
from step1 import ask, go_home, hire, order, serve

def pack(data): return base64.urlsafe_b64encode(data).decode().rstrip("=")
def unpack(text): return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))

class Coaster:
    def __init__(self, secret): self.secret = secret.encode()
    def sign(self, text): return pack(hmac.new(self.secret, text.encode(), hashlib.sha256).digest())
    def save(self, cookie, cart):
        text = pack(b'{"alg":"HS256"}') + "." + pack(json.dumps({"cart": cart}).encode())
        return text + "." + self.sign(text)
    def load(self, cookie):
        text, _, signature = cookie.rpartition(".")
        if not hmac.compare_digest(self.sign(text).encode(), signature.encode()):
            raise ValueError("not our signature")
        return json.loads(unpack(text.split(".")[1]))["cart"]

if __name__ == "__main__":
    if sys.argv[1:2] == ["serve"]: serve(Coaster(sys.argv[2]))
    paulo, amina = hire(__file__, "garden-key"), hire(__file__, "garden-key")
    early = ask(paulo, "POST", "/glass")[1]                 # Nadia keeps a copy of her first coaster
    cart, cookie = order(paulo)
    print("the cookie     ", cookie)
    print("Amina is asked ", ask(amina, "GET", "/", cookie)[0])
    go_home(paulo); paulo = hire(__file__, "garden-key")
    print("a new Paulo    ", ask(paulo, "GET", "/", cookie)[0])
    head, body, signature = cookie.split(".")
    cheap = pack(unpack(body).replace(b'"glass": 3', b'"glass": 1'))
    print("two rubbed out ", ask(paulo, "GET", "/", f"{head}.{cheap}.{signature}")[0])
    print("the early copy ", ask(paulo, "GET", "/", early)[0])
    go_home(paulo); go_home(amina)
