"""Exercise 1: a complaint gets a place where one can ask. Run: python3 ex1.py"""
from step1 import Shop, send
from step2 import Careful


class FollowsUp(Careful):
    def complaint(self, fields):
        number = len(self.server.complaints) + 1
        self.server.complaints[number] = "somebody is looking at it"
        self.answer(202, f"we'll look into it, ask at /complaints/{number}", Location=f"/complaints/{number}")

    def do_GET(self):
        for number, state in self.server.complaints.items():
            if self.path == f"/complaints/{number}":
                return self.answer(200, state)
        self.answer(404, "no such complaint")


shop = Shop(FollowsUp)
shop.complaints = {}
_, where, _ = send(shop, "POST", "/complaints", "text=scratched")
send(shop, "GET", where)
shop.complaints[1] = "new prints lie at the counter"         # Mr. Albers has done his part
assert send(shop, "GET", where)[2].startswith("new prints")
