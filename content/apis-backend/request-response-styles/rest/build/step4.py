# Step 4: break it with a GET that deletes, then repair it. Run: python3 step4.py
import http.client, json
from step1 import folders, open_counter, send
from step2 import Guarded, lock, versions

class Careless(Guarded):
    def do_GET(self):
        if self.path.endswith("/delete"):       # a look that destroys
            with lock: folders.pop(self.path[:-len("/delete")], None)
            return self.answer(200, {"deleted": True})
        if self.path != "/orders": return super().do_GET()
        self.answer(200, [{"self": path, "delete": path + "/delete"} for path in sorted(folders)])

class Honest(Guarded):
    def do_GET(self):
        if self.path != "/orders": return super().do_GET()
        self.answer(200, [{"self": path, "delete": path} for path in sorted(folders)])
    def do_DELETE(self):                        # destroy, with a form of its own
        with lock: known = folders.pop(self.path, None)
        self.answer(204 if known else 404)

def eager_helper(port, start):                  # fetches everything that a page links to, "to save time"
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request("GET", start); page = json.loads(line.getresponse().read())
    for row in page:
        for link in row.values():
            line.request("GET", link); reply = line.getresponse(); reply.read()
            print("  helper GET", link, "->", reply.status)

if __name__ == "__main__":
    for counter in (Careless, Honest):
        for number in ("2041", "2042"):
            folders["/orders/" + number], versions["/orders/" + number] = {"phone": "4010", "leave_at": "baker"}, 7
        port = open_counter(counter)
        print(f"--- {counter.__name__}: {len(folders)} folders"); eager_helper(port, "/orders")
        print("folders left:", len(folders))
    send(port, "Ines", "DELETE", "/orders/2042")
    send(port, "Ines", "DELETE", "/orders/2042")
    print("folders left:", len(folders))
