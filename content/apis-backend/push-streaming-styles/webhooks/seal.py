"""Bo checks the seal, and strangers try to get past him. Run: python3 seal.py"""
import base64, hashlib, hmac, json, time
from capacity import FAT
from request import SECRET, WHEN

def seal(secret, number, when, raw_body):
    key = base64.b64decode(secret.removeprefix("whsec_"))
    return "v1," + base64.b64encode(hmac.new(key, f"{number}.{when}.".encode() + raw_body, hashlib.sha256).digest()).decode()

def signature_is_good(headers, raw_body, secrets, now=None, tolerance=300):
    """raw_body: the bytes exactly as they came. secrets: Bo's own ones for this URL, two of them during a change."""
    number, when, seals = (headers.get("Webhook-" + name) or "" for name in ("Id", "Timestamp", "Signature"))
    if not (when.isascii() and when.isdigit() and len(when) <= 12): return False
    if abs((time.time() if now is None else now) - int(when)) > tolerance: return False      # too old, or from the future
    good = False
    for secret in secrets:
        right = seal(secret, number, when, raw_body).encode()
        for one in seals.split(" "): good |= hmac.compare_digest(right, one.encode())        # takes the same time for each wrong seal
    return good

if __name__ == "__main__":
    mine, new = "whsec_" + base64.b64encode(SECRET).decode(), "whsec_" + base64.b64encode(b"another-demo-secret-of-32-bytes!").decode()
    body, now = FAT.encode(), int(WHEN) + 2
    head = {"Webhook-Id": "evt_5C8W2NTR", "Webhook-Timestamp": WHEN, "Webhook-Signature": seal(mine, "evt_5C8W2NTR", WHEN, body)}
    both = {**head, "Webhook-Signature": seal(new, "evt_5C8W2NTR", WHEN, body) + " " + head["Webhook-Signature"]}
    again = json.dumps(json.loads(body)).encode()            # the same content, written again: only spaces are new
    for what, expected, result in [
            ("the real call", True, signature_is_good(head, body, [mine], now)),
            ("one digit of the total changed", False, signature_is_good(head, body.replace(b"12990", b"12991"), [mine], now)),
            ("the JSON read and written again", False, signature_is_good(head, again, [mine], now)),
            ("another event number", False, signature_is_good({**head, "Webhook-Id": "evt_1"}, body, [mine], now)),
            ("the real call, played again 6 minutes later", False, signature_is_good(head, body, [mine], now + 360)),
            ("a clock that is 6 minutes ahead", False, signature_is_good(head, body, [mine], now - 360)),
            ("no seal at all", False, signature_is_good({}, body, [mine], now)),
            ("the secret of another shop", False, signature_is_good(head, body, [new], now)),
            ("secret is being changed, Bo knows only the old one", True, signature_is_good(both, body, [mine], now)),
            ("secret is being changed, Bo knows only the new one", True, signature_is_good(both, body, [new], now))]:
        assert result is expected, what
        print(f"{what:52}{'good' if result else '401'}")
