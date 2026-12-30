# Step 2: replace a sheet, first without and then with its version. Run: python3 step2.py
import threading
from step1 import Archive, folders, open_counter, send

versions, lock = {}, threading.Lock()

class Versioned(Archive):
    guard, label = False, "max-age=1"
    def store(self, path, sheet):
        folders[path], versions[path] = sheet, versions.get(path, 0) + 1
    def do_GET(self):
        with lock: sheet, tag = folders.get(self.path), f'"{versions.get(self.path)}"'
        if sheet is None: self.answer(404, {"error": "no such folder"})
        elif self.headers.get("If-None-Match") == tag: self.answer(304, ETag=tag, Cache_Control=self.label)
        else: self.answer(200, sheet, ETag=tag, Cache_Control=self.label)
    def do_PUT(self):                           # replace
        sheet, seen = self.sheet(), self.headers.get("If-Match")
        with lock:                              # compare and write in one piece
            now = f'"{versions.get(self.path)}"'
            if sheet is None: status = 400
            elif self.path not in folders: status = 404
            elif self.guard and seen is None: status = 428
            elif self.guard and seen != now: status = 412
            else:
                self.store(self.path, sheet)
                status, now = 200, f'"{versions[self.path]}"'
        if status == 200: self.answer(200, sheet, ETag=now)
        else: self.answer(status, {"error": {400: "hand in a JSON object", 404: "no such folder", 428: "which version did you see?",
                                             412: "the sheet has changed"}[status]})

class Guarded(Versioned): guard = True

def two_people(port):
    folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker"}, 7
    sheets, tags = {}, {}
    for who in ("Ines", "Tom"):
        _, fields, sheets[who] = send(port, who, "GET", "/orders/2041")
        tags[who] = fields["ETag"]
    sheets["Ines"]["phone"], sheets["Tom"]["leave_at"] = "5020", "florist"
    for who in ("Ines", "Tom"):
        status, _, _ = send(port, who, "PUT", "/orders/2041", sheets[who], If_Match=tags[who])
    if status == 412:                           # Tom looks again and puts his change on the new sheet
        _, fields, sheet = send(port, "Tom", "GET", "/orders/2041")
        send(port, "Tom", "PUT", "/orders/2041", {**sheet, "leave_at": "florist"}, If_Match=fields["ETag"])
    print("in the cellar:", folders["/orders/2041"], "version", versions["/orders/2041"])

if __name__ == "__main__":
    print("--- the clerk ignores the version"); two_people(open_counter(Versioned))
    print("--- the clerk compares"); two_people(open_counter(Guarded))
