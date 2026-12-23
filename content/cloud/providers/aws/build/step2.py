"""Step 2: a counter that checks the seal. A real HTTP server on a free port.
Run: python3 step2.py"""
import hmac, re, threading, urllib.error, urllib.request
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import sign, SECRET

NOW = datetime(2026, 12, 15, 17, 0, 0)                  # the clock on the wall of the counter
HERE = ("us-east-1", "ec2")
KEYS = {"AKIDEXAMPLE": (SECRET, "stage-manager")}       # key ID -> its secret and its badge
stamp = lambda t: t.strftime("%Y%m%dT%H%M%SZ")

def check(method, path, headers, body):
    """Returns (status, message, badge)."""
    found = re.match(r"AWS4-HMAC-SHA256 Credential=(\w+)/(\d+)/([\w-]+)/([\w-]+)/aws4_request, "
                     r"SignedHeaders=([\w;-]+), Signature=(\w+)", headers.get("authorization", ""))
    if not found: return 403, "MissingAuthenticationToken", None
    key_id, day, region, service, names, seal = found.groups()
    if key_id not in KEYS: return 403, "InvalidClientTokenId", None
    if not {"host", "x-amz-date"} <= set(names.split(";")): return 403, "host and date must be signed", None
    if (region, service) != HERE: return 403, f"Credential should be scoped to a valid Region, not {region}", None
    age = NOW - datetime.strptime(headers["x-amz-date"], "%Y%m%dT%H%M%SZ")
    if abs(age) > timedelta(minutes=5): return 403, f"Signature expired: {age} old", None
    secret, badge = KEYS[key_id]
    signed = {n: headers[n] for n in names.split(";")}
    mine = sign(secret, method, path, signed, body, region, service)[2]
    if not hmac.compare_digest(mine, seal): return 403, "SignatureDoesNotMatch", None
    return 200, "the seal fits", badge

def serve(answer):
    class Counter(BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("content-length", 0)))
            status, message, badge = check("POST", self.path, {k.lower(): v for k, v in self.headers.items()}, body)
            if status == 200: status, message = answer(badge, body.decode())
            data = message.encode()
            self.send_response(status); self.send_header("content-length", str(len(data)))
            self.end_headers(); self.wfile.write(data)
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Counter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def send(port, body, secret=SECRET, region="us-east-1", when=NOW, change=None):
    headers = {"host": f"127.0.0.1:{port}", "x-amz-date": stamp(when)}
    scope, _, seal = sign(secret, "POST", "/", headers, body.encode(), region, "ec2")
    headers["authorization"] = (f"AWS4-HMAC-SHA256 Credential=AKIDEXAMPLE/{scope}, "
                                f"SignedHeaders=host;x-amz-date, Signature={seal}")
    request = urllib.request.Request(f"http://127.0.0.1:{port}/", (change or body).encode(), headers)
    try:
        with urllib.request.urlopen(request) as r: return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()

if __name__ == "__main__":
    port = serve(lambda badge, body: (200, f"the seal fits, badge {badge}")).server_port
    slip = "Action=RunInstances&Count=6"
    print("as it should be   ", *send(port, slip))
    print("6 became 60       ", *send(port, slip, change=slip + "0"))
    print("another ring      ", *send(port, slip, secret="guessed"))
    print("ten minutes old   ", *send(port, slip, when=NOW - timedelta(minutes=10)))
    print("for another house ", *send(port, slip, region="eu-west-1"))
