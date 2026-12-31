# Step 4: whom is this page for? What isn't clearly for everybody never goes into the drawer.
# Run: python3 step4.py, or python3 step4.py careless
import re
import sys
import step1
import step3
from step1 import Copy, ask


class Origin(step1.Origin):
    page_headers = {}                         # what the programmer forgot: no Cache-Control

    def answer(self, path, cookie):
        copy = super().answer(path, cookie)
        if path == "/my-orders":
            who = re.fullmatch(r"name=(\w{1,20})", cookie, re.A)
            copy = Copy(200, dict(self.page_headers), b"Orders of %s\n" % (who[1] if who else "nobody").encode())
        return copy


class Edge(step3.Edge):
    careless = False                          # True: whatever has no rule is kept for 60 seconds

    def for_all(self, copy):
        rule = copy.headers.get("Cache-Control", "").lower()
        if self.careless and not rule:
            copy.life = 60
        if "Set-Cookie" in copy.headers or "Vary" in copy.headers or re.search("private|no-store|no-cache", rule):
            return False
        return copy.life > 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["careless"], ["careless", "private"]):
        sys.exit("say nothing, or: careless, or: careless private")
    Edge.careless = "careless" in sys.argv
    if "private" in sys.argv:
        Origin.page_headers = {"Cache-Control": "private"}
    shop = Edge("GRU1", Origin().port)
    shop.second_time = False
    for name in ("Joaquim", "Nina"):
        copy = ask(shop.port, "/my-orders", f"name={name}")
        print(f"{name:8} gets: {copy.body.decode().strip():18} ({copy.headers['Cache-Status']})")
