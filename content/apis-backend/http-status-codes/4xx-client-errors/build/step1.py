# Step 1: a counter that says no, for each reason with another number. Run: python3 step1.py
import datetime, json, sys, threading, time
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SHEETS = {"ord_7Q2M9KX4": {"shop": "duarte", "state": "waiting", "version": 8, "date": "2027-02-26"},
          "ord_3B6R1XC2": {"shop": "duarte", "state": "collected", "version": 9, "date": "2027-02-20"},
          "ord_5T8W3NH6": {"shop": "duarte", "state": "sent back", "version": 4, "date": "2027-01-08"}}
KEYS = {"key_duarte": ("duarte", "read write"), "key_ruben": ("duarte", "read"),
        "key_timo": ("duarte", "read write"), "key_curious": ("other-shop", "read write")}
LIMITS, WINDOW, asked = {"key_timo": 3}, 2.0, {}           # Timo may ask 3 times in 2 seconds, everybody else 1,000 times
ONE_AT_A_TIME = threading.Lock()                           # nobody changes a sheet between check 5 and the writing

class No(Exception):
    def __init__(self, status, why, **headers): self.status, self.why, self.headers = status, why, headers

def who(r):                                                # 1. who is asking?
    if len(r.headers.get_all("Authorization", [])) > 1: raise No(400, "one-key-only")
    kind, _, key = (r.headers["Authorization"] or "").partition(" ")
    r.key = key.strip() if kind.lower() == "bearer" else ""
    wrong = ', error="invalid_token"' if r.key else ""     # a key that's wrong or too old is named, a missing one isn't
    if r.key not in KEYS: raise No(401, "log-in-first", WWW_Authenticate='Bearer realm="orchard"' + wrong)
    r.shop, r.rights = KEYS[r.key]
def pace(r):                                               # 2. how often?
    recent = asked[r.key] = [t for t in asked.get(r.key, []) if time.monotonic() - t < WINDOW]
    if len(recent) >= LIMITS.get(r.key, 1000): raise No(429, "rate-limit", Retry_After="2")
    recent.append(time.monotonic())
def exists(r):                                             # 3. does it exist FOR THIS SHOP?
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet or r.sheet["shop"] != r.shop: raise No(404, "no-such-order")
    if r.sheet["state"] == "sent back": raise No(410, "sent-back-to-sender")
def rights(r):                                             # 4. may this key do that?
    if r.need not in r.rights: raise No(403, "key-may-only-read")
def version(r):                                            # 5. does the caller know the newest sheet?
    if not r.seen: raise No(428, "say-which-version-you-saw")
    seen = [v.strip() for v in r.seen.split(",")]          # one version, several, or * for "any, if the sheet exists"
    if "*" not in seen and f'"{r.sheet["version"]}"' not in seen: raise No(412, "sheet-has-changed")
def syntax(r):                                             # 6. can the body be read?
    try: r.date = json.loads(r.body)["date"]
    except (ValueError, KeyError, TypeError, RecursionError): raise No(400, "body-is-not-readable")
def meaning(r):                                            # 7. does it make sense?
    try: datetime.date.fromisoformat(r.date)
    except (ValueError, TypeError): raise No(422, "no-such-date")
def state(r):                                              # 8. is it still possible?
    if r.sheet["state"] == "collected": raise No(409, "already-collected")
READ, WRITE = [who, pace, exists, rights], [who, pace, exists, rights, version, syntax, meaning, state]

class Counter(BaseHTTPRequestHandler):
    def do_GET(self): self.need = "read"; self.serve(READ)
    def do_PATCH(self): self.need = "write"; self.serve(WRITE)
    def serve(self, checks):
        self.seen, length = self.headers["If-Match"], self.headers["Content-Length"] or "0"
        try:
            if not length.isdecimal(): raise No(400, "length-is-not-a-number")
            if len(length) > 9 or int(length) > 10_000: raise No(413, "body-over-10-kB")            # decided before a byte of it is read
            self.body = self.rfile.read(int(length))
            with ONE_AT_A_TIME:
                for check in checks: check(self)
                if self.need == "write": self.sheet.update(date=self.date, version=self.sheet["version"] + 1)
            status, kind, headers = 200, "application/json", {"ETag": f'"{self.sheet["version"]}"'}
            answer = {k: self.sheet[k] for k in ("state", "date")}
        except No as no:
            status, kind, headers = no.status, "application/problem+json", no.headers
            answer = {"type": "https://api.orchard.example/problems/" + no.why, "status": no.status}
        body = json.dumps(answer, separators=(",", ":")).encode()
        self.send_response_only(status)
        for name, value in {"Content-Type": kind, "Content-Length": len(body), **headers}.items():
            self.send_header(name.replace("_", "-"), str(value))
        self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass                        # no log

def ask(port, method, order, key=None, seen=None, body=None):
    line = HTTPConnection("127.0.0.1", port, timeout=10)
    headers = {**({"Authorization": f"Bearer {key}"} if key else {}), **({"If-Match": seen} if seen else {})}
    line.request(method, f"/v1/orders/{order}/delivery", body, headers)
    r = line.getresponse(); text = r.read().decode(); line.close()
    return r.status, dict(r.getheaders()), json.loads(text)

def start():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Counter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

ORDER, GOOD = "ord_7Q2M9KX4", '{"date":"2027-02-27"}'
PEOPLE = [("no paper", ORDER, None, '"8"', GOOD), ("Ruben", ORDER, "key_ruben", '"8"', GOOD),
          ("Lotte", "ord_7Q2M9KX5", "key_duarte", '"8"', GOOD), ("Ida", "ord_5T8W3NH6", "key_duarte", '"4"', GOOD),
          ("Paul", ORDER, "key_duarte", '"8"', '{"date":"2027-0'), ("Greta", ORDER, "key_duarte", '"8"', '{"date":"2027-02-30"}'),
          ("Omar", "ord_3B6R1XC2", "key_duarte", '"9"', GOOD), ("Nele", ORDER, "key_duarte", '"7"', GOOD),
          ("the curious", ORDER, "key_curious", '"8"', GOOD), ("Mrs. Duarte", ORDER, "key_duarte", '"8"', GOOD)]
if __name__ == "__main__":
    port = start()
    for name, *call in PEOPLE:
        status, headers, answer = ask(port, "PATCH", *call)
        print(f"{name:12} {status}  {answer.get('type', '').rsplit('/', 1)[-1] or answer}")
    for turn in range(4): status, headers, answer = ask(port, "GET", ORDER, "key_timo")
    print(f"{'Timo, 4th':12} {status}  {answer['type'].rsplit('/', 1)[-1]}, Retry-After: {headers['Retry-After']}")
