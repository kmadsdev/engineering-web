# Step 4: a link in a mail, and who opens it before Ida does. Run: python3 step4.py
import threading
from step1 import House, open_house, send

bid, desk = {}, threading.Lock()
class Link(House):
    acts = True                                        # True: the GET confirms. False: the GET shows a button
    def confirm(self):
        if self.path != "/confirm?t=k7": return self.answer(404, "no such link")
        with desk:
            first = bid["used"] is None
            if first: bid.update(used=self.who(), state="confirmed")
        self.answer(200, "bid confirmed") if first else self.answer(410, "link already used")
    def do_GET(self):
        if self.acts: return self.confirm()
        self.answer(200, '<form method="post"><button>Confirm 480 for lot 212</button></form>')
    def do_POST(self): self.answer(405, Allow="GET") if self.acts else self.confirm()

STORY = [(2, "mail filter", "GET"), (41, "chat preview", "GET"), (70, "Ida", "GET"), (90, "Ida", "POST")]

def play(acts, story=STORY):
    Link.acts = acts; bid.update(used=None, state="waiting"); port = open_house(Link)
    print("the link acts:" if acts else "the link shows a button:")
    for seconds, who, method in story:
        if acts and method == "POST": continue         # there's no button to press
        status, _, text = send(port, who, method, "/confirm?t=k7")
        shown = "page with a button" if "<button>" in text else text
        print(f"  9:{seconds // 60:02}:{seconds % 60:02}  {who:<12} {method:<4} -> {status} {shown:<18} bid: {bid['state']}")
    return bid["used"]

if __name__ == "__main__":
    assert play(True) == "mail filter"                 # confirmed before the mail was delivered
    assert play(False) == "Ida"
