# Step 5: the line breaks. Who may ask again, and how the second look gets cheaper. Run: python3 step5.py
import hashlib, http.client
from step1 import book, open_house, send
from step3 import Honest

offer, cuts = {"212": 480}, []                         # Ida's bid. cuts: requests whose answer gets lost
class Shaky(Honest):
    def answer(self, status, text="", **fields):
        if cuts: cuts.pop(); self.close_connection = True; return      # the work is done, the answer is lost
        tag = '"' + hashlib.sha256(text.encode()).hexdigest()[:8] + '"'
        if self.command == "GET" and status == 200:
            if self.headers.get("If-None-Match") == tag: status, text = 304, ""
            fields["ETag"] = tag
        super().answer(status, text, **fields)
    def do_POST(self):
        if self.path != "/lots/212/raise": return super().do_POST()
        offer["212"] += 10; self.answer(200, f"now {offer['212']}")

def stubborn(port, who, method, path):                 # repeats everything, which is right for GET only
    for attempt in (1, 2):
        try: return attempt, send(port, who, method, path)[0]
        except http.client.RemoteDisconnected: pass
    raise TimeoutError("gave up after two attempts")

if __name__ == "__main__":
    port = open_house(Shaky)
    cuts.append(1); print("GET  /lots/212       attempts, status:", *stubborn(port, "Ida", "GET", "/lots/212"),
                          "| book:", len(book), "lines | bid:", offer["212"])
    cuts.append(1); print("POST /lots/212/raise attempts, status:", *stubborn(port, "Ida", "POST", "/lots/212/raise"),
                          "| bid:", offer["212"], "instead of 490")
    status, fields, text = send(port, "Ida", "GET", "/lots/212")
    print("first look: ", status, len(text), "bytes, ETag", fields["ETag"])
    status, _, text = send(port, "Ida", "GET", "/lots/212", If_None_Match=fields["ETag"])
    print("second look:", status, len(text), "bytes")
