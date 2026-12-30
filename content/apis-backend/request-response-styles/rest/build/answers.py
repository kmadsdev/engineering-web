# The answers to the exercises. Run: python3 answers.py
import threading
from http.server import ThreadingHTTPServer
from step1 import Archive, call, folders, open_counter, send
from step2 import Guarded, Versioned, versions
from step3 import Shelf
ThreadingHTTPServer.request_queue_size = 64     # room for eight clerks who all knock at once
folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker", "total": 12990}, 7

# --- 1
class Polite(Guarded):
    def do_DELETE(self): self.answer(405, {"error": "not for this folder"}, Allow="GET, PUT")

send(open_counter(Polite), "Tom", "DELETE", "/orders/2041")

# --- 2
class Loose(Guarded):
    allowed = {"phone", "leave_at", "total", "owner"}
    def do_PATCH(self):
        change = self.sheet()
        if change is None or self.path not in folders: return self.answer(400 if change is None else 404, {"error": "a JSON object, for a folder that exists"})
        if set(change) - self.allowed:
            return self.answer(422, {"error": f"not yours: {sorted(set(change) - self.allowed)}"})
        self.store(self.path, {**folders[self.path], **change})
        self.answer(200, folders[self.path])
class Strict(Loose): allowed = {"phone", "leave_at"}

for counter in (Loose, Strict):
    send(open_counter(counter), "Eve", "PATCH", "/orders/2041", {"phone": "5020", "total": 1})

# --- 3
class Me(Archive):
    label = "max-age=60"
    def do_GET(self): self.answer(200, {"you_are": self.headers["Authorization"]}, Cache_Control=self.label)
class PrivateMe(Me): label = "private, max-age=60"
class CarefulShelf(Shelf):
    def seconds(self, fields):
        return 0 if "private" in fields.get("Cache-Control", "") else super().seconds(fields)

for counter, shelf in ((Me, Shelf), (Me, CarefulShelf), (PrivateMe, CarefulShelf)):
    Shelf.cellar, shelf.copies = open_counter(counter), {}
    port = open_counter(shelf)
    print(counter.__name__, "behind", shelf.__name__)
    for who in ("Ines", "Tom"): send(port, who, "GET", "/me", Authorization=who)

# --- 4
def add_visits(port):
    for _ in range(25):
        while True:
            _, fields, sheet = call(port, "GET", "/orders/2041")
            status, _, _ = call(port, "PUT", "/orders/2041", {"visits": sheet["visits"] + 1}, If_Match=fields["ETag"])
            if status == 200: break
            refused.append(status)

for counter in (Versioned, Guarded):
    folders["/orders/2041"], refused, port = {"visits": 0}, [], open_counter(counter)
    clerks = [threading.Thread(target=add_visits, args=(port,)) for _ in range(8)]
    for clerk in clerks: clerk.start()
    for clerk in clerks: clerk.join()
    print(f"{counter.__name__}: 200 visits added, the sheet says {folders['/orders/2041']['visits']}, refused: {len(refused)}")
