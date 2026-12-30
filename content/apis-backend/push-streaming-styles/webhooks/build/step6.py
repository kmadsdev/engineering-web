"""Step 6: the number of the lock gate. The address is checked, and the call goes to exactly the address that was checked."""
import http.client, ipaddress, json, socket, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlsplit
from step1 import EVENT, Handler, Server

# On this computer every address is "inside". So we play: ::1 is the internet, 127.0.0.1 is Orchard's own network.
PLAYS_INTERNET = {"::1"}
NAMES = {}                                                   # name -> the answers of the name service, one after the other

def lookup(name):
    """What the name service says now. A customer controls the answers for their own name, and may change them."""
    answers = NAMES.get(name)
    if answers: return answers.pop(0) if len(answers) > 1 else answers[0]
    try: return socket.getaddrinfo(name, None, type=socket.SOCK_STREAM)[0][4][0]      # the real name service
    except (OSError, UnicodeError): return ""

ALSO_BLOCKED = [ipaddress.ip_network(n) for n in ("192.0.0.0/24", "192.88.99.0/24", "3fff::/20", "168.63.129.16")]   # some versions of the library miss three of them. The last is Azure's own, inside though it looks public

def outside(address):
    """The real rule, plus the exception for our play."""
    if address in PLAYS_INTERNET: return True
    try: ip = ipaddress.ip_address(address)
    except ValueError: return False                          # not an address: don't guess
    if any(ip in net for net in ALSO_BLOCKED): return False
    if ip.version == 6 and ip not in ipaddress.ip_network("2000::/3"): return False
    if ip.version == 6 and (ip.sixtofour or ip.teredo): return False      # an old IPv4 address in disguise
    return ip.is_global and not ip.is_multicast

class ByName(http.client.HTTPConnection):
    def connect(self): self.sock = socket.create_connection((lookup(self.host), self.port), self.timeout)
class ByNameHandler(urllib.request.HTTPHandler):
    def http_open(self, request): return self.do_open(ByName, request)

def check_then_call(url, event):
    """Looks safe: the address is checked first. Then a normal HTTP library makes the call."""
    if not outside(lookup(urlsplit(url).hostname)): return "stopped"
    request = urllib.request.Request(url, json.dumps(event).encode(), {"Content-Type": "application/json"})
    with urllib.request.build_opener(ByNameHandler).open(request, timeout=0.5) as answer: return answer.status

def lookup_within(name, seconds):
    """The customer's name server may be slow too, so nobody waits for it longer than that."""
    found = []
    asking = threading.Thread(target=lambda: found.append(lookup(name)), daemon=True)
    asking.start(); asking.join(seconds)
    return found[0] if found else None

def safe_post(url, event, limit=0.5):
    """One lookup, one check, one connection to that address. No redirect, and one clock for the whole call."""
    end = time.monotonic() + limit
    try: parts = urlsplit(url); port = parts.port or 80
    except ValueError: return "stopped"
    if parts.scheme != "http" or not parts.hostname or not all("!" <= c <= "~" for c in url): return "stopped"
    address = lookup_within(parts.hostname, limit)
    if address is None: return "no answer"
    if not outside(address): return "stopped"
    body = json.dumps(event).encode()
    target = (parts.path or "/") + ("?" + parts.query if parts.query else "")
    head = (f"POST {target} HTTP/1.1\r\nHost: {parts.netloc.rpartition('@')[2]}\r\nContent-Type: application/json\r\n"
            f"Webhook-Id: {event['id']}\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n")
    try:
        with socket.create_connection((address, port), max(0.001, end - time.monotonic())) as line:
            line.settimeout(max(0.001, end - time.monotonic()))
            line.sendall(head.encode() + body)
            heard = b""
            while b"\n" not in heard and len(heard) < 1024:  # three digits are enough, the rest isn't read
                left = end - time.monotonic()
                if left <= 0: return "no answer"
                line.settimeout(left)
                piece = line.recv(1024 - len(heard))
                if not piece: break
                heard += piece
        words = heard.split(b" ")
        return int(words[1][:3]) if len(words) > 1 and words[0].startswith(b"HTTP/1.") and words[1][:3].isdigit() else "no answer"
    except OSError: return "no answer"

opened = []
class Gate(BaseHTTPRequestHandler):
    """A machine inside. It has no password, because "nobody from outside can reach it"."""
    def do_GET(self): opened.append(self.command); self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()
    do_POST = do_GET
    def log_message(self, *words): pass
class Server6(Server): address_family = socket.AF_INET6

def run(server):
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server.server_port

def main():
    gate = run(Server(("127.0.0.1", 0), Gate))
    class Mover(Handler):                                    # "please call this other number"
        def answer(self, status):
            self.send_response(302); self.send_header("Location", f"http://127.0.0.1:{gate}/open"); self.send_header("Content-Length", "0"); self.end_headers()
    honest, mover = Server6(("::1", 0), Handler), Server6(("::1", 0), Mover)
    honest.on_event = mover.on_event = lambda event: 200
    p, m = run(honest), run(mover)
    cases = [("Bo's real shop", f"http://hooks.bo.example:{p}/orchard", {"hooks.bo.example": ["::1"]}),
             ("the inside address itself", f"http://127.0.0.1:{gate}/open", {}),
             ("a name for it", f"http://shop.example:{gate}/open", {"shop.example": ["127.0.0.1"]}),
             ("a name that changes its mind", f"http://twoface.example:{gate}/open", {"twoface.example": ["::1", "127.0.0.1"]}),
             ("a redirect to it", f"http://moved.example:{m}/", {"moved.example": ["::1"]})]
    print("the customer's address          check, then call        one lookup, one address")
    for what, url, names in cases:
        cells = []
        for call in (check_then_call, safe_post):
            NAMES.clear(); NAMES.update({k: list(v) for k, v in names.items()}); opened.clear()
            heard = call(url, EVENT)
            cells.append(f"{heard}, GATE OPENS" if opened else f"{heard}")
            assert not (opened and call is safe_post)
        print(f"{what:30}  {cells[0]:22}  {cells[1]}")

if __name__ == "__main__": main()
