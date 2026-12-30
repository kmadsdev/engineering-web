"""The whole request that Bo's server receives, with a real signature. Run: python3 request.py"""
import base64, hashlib, hmac, sys
from capacity import FAT
SECRET = base64.b64decode("b3JjaGFyZC1kZW1vLWZvci1iby1vbmx5LTIwMjY=")   # agreed on when Bo registered. A demo value
WHEN = "1773480414"                                           # March 14, 2026, 09:26:54 UTC, in seconds since 1970
def sign(number, when, body):
    """The rule of Standard Webhooks: number, time and body, joined by dots, then HMAC-SHA256."""
    return "v1," + base64.b64encode(hmac.new(SECRET, f"{number}.{when}.{body}".encode(), hashlib.sha256).digest()).decode()
HEAD = ["POST /orchard HTTP/1.1", "Host: hooks.bo.example", "User-Agent: Orchard-Events/1", "Content-Type: application/json",
        "Webhook-Id: evt_5C8W2NTR", f"Webhook-Timestamp: {WHEN}", f"Webhook-Signature: {sign('evt_5C8W2NTR', WHEN, FAT)}", f"Content-Length: {len(FAT)}"]
if __name__ == "__main__":
    head = "\r\n".join(HEAD) + "\r\n\r\n"
    for text in HEAD: print(text)
    print()
    for i in range(0, len(FAT), 96): print(FAT[i:i + 96])
    print(f"\n{len(head)} B of headers + {len(FAT)} B of body = {len(head) + len(FAT)} B")
