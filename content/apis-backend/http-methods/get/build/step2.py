# Step 2: the manager's idea. Who opens the card has bought the piece. Run: python3 step2.py
import re
from step1 import House, lots, open_house, send, sold

class Careless(House):
    def card(self, n): return f"<a href='/lots/{n}/buy'>card</a>"
    def do_GET(self):
        n = {f"/lots/{n}/buy": n for n in lots}.get(self.path)
        if n:                                          # a look that buys
            lot = lots[n]
            if lot["owner"]: return self.answer(409, "sold to " + lot["owner"])
            lot["owner"] = self.who()
            return self.answer(200, "sold to you")
        super().do_GET()

def crawl(port, who, start="/lots"):                   # reads each page and follows every link on it, once
    seen, todo = {start}, [start]
    while todo:
        _, _, page = send(port, who, "GET", todo.pop(0))
        for link in re.findall(r"href='(/[^']*)'", page):      # only addresses of this house
            if link not in seen: seen.add(link); todo.append(link)
    return len(seen)

if __name__ == "__main__":
    port = open_house(Careless)
    print("sold at 9:00:", sold())
    print("requests of the inventory man, all GET:", crawl(port, "inventory man"))
    print("sold at noon:", sold())
    print("Ida  GET /lots/212/buy ->", *send(port, "Ida", "GET", "/lots/212/buy")[::2])
