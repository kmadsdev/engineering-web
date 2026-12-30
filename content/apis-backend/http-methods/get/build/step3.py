# Step 3: the card is for reading again, and buying gets a button. Run: python3 step3.py
import re, threading
from step1 import House, lots, open_house, send, sold
from step2 import crawl

desk = threading.Lock()                               # one slip at a time

class Honest(House):
    def card(self, n): return f'<form method="post" action="/lots/{n}/buy"><button>Buy</button></form>'
    def do_GET(self):
        if self.path.endswith("/buy"): return self.answer(405, "press the button", Allow="POST")
        super().do_GET()
    def do_POST(self):
        size = self.headers.get("Content-Length", "0")
        if not re.fullmatch(r"\d{1,4}", size, re.A): self.close_connection = True; return self.answer(400, "a form is short")
        self.rfile.read(int(size))
        lot = lots.get({f"/lots/{n}/buy": n for n in lots}.get(self.path))
        if not lot: return self.answer(404, "no such lot")
        with desk:                                     # look and decide in one go, or two people buy the same vase
            if lot["owner"] is None: lot["owner"] = self.who()
        if lot["owner"] != self.who(): return self.answer(409, "sold to " + lot["owner"])
        self.answer(303, Location=self.path[:-len("/buy")])    # "done, now look over there"

if __name__ == "__main__":
    port = open_house(Honest)
    print("requests of the inventory man:", crawl(port, "inventory man"), "| sold:", sold())
    status, fields, _ = send(port, "Ida", "POST", "/lots/212/buy")
    print("Ida  POST /lots/212/buy ->", status, fields["Location"], "| sold:", sold())
    print("Ben  POST /lots/212/buy ->", *send(port, "Ben", "POST", "/lots/212/buy")[::2])
    print("Ben  GET  /lots/212/buy ->", *send(port, "Ben", "GET", "/lots/212/buy")[::2])
    replies = []
    crowd = [threading.Thread(target=lambda who: replies.append(send(port, who, "POST", "/lots/7/buy")[0]), args=(f"guest {i}",)) for i in range(20)]
    for guest in crowd: guest.start()
    for guest in crowd: guest.join()
    print("20 guests at once for lot 7:", replies.count(303), "bought it,", replies.count(409), "were told that it's sold")
