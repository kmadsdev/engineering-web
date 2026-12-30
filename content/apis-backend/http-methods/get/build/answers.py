# The answers to the exercises. Run: python3 answers.py 1   (or 2, 3, 4)
import sys
from itertools import permutations
from urllib.parse import parse_qsl, urlencode
import step1, step2, step3, step4
from step1 import lots, open_house, send, sold

def one():                                             # Ida changes her mind after the preview
    for acts in (True, False):
        step4.play(acts, step4.STORY[:2]); print("  Ida never opened the link. bid:", step4.bid["state"])

def two():                                             # an inventory man who presses buttons too
    port = open_house(step3.Honest)
    for n in lots:
        if "<button>" in send(port, "eager", "GET", f"/lots/{n}")[2]: send(port, "eager", "POST", f"/lots/{n}/buy")
    print("sold:", sold())

def three():                                           # does any GET change something that isn't a log?
    for house in (step2.Careless, step3.Honest):
        for lot in lots.values(): lot["owner"] = None
        port, guilty = open_house(house), []
        for path in ("/lots", "/lots/7", "/lots/7/buy", "/lots/999"):
            before = repr(lots); send(port, "test", "GET", path)
            if repr(lots) != before: guilty.append(path)
        print(f"{house.__name__:<8} GET routes that change something: {guilty}")

def four():                                            # one question, how many keys in the cache?
    defaults, known = {"page": "1"}, {"room", "sort", "page"}
    def key(query): return urlencode(sorted((k, v) for k, v in parse_qsl(query) if k in known and defaults.get(k) != v))
    asked = ["&".join(p) for p in permutations(["room=2", "sort=price", "page=1", "utm_source=mail"])]
    asked += ["&".join(p) for p in permutations(["room=2", "sort=price"])]
    print("spellings:", len(set(asked)), "| keys after cleaning:", {key(q) for q in asked})

{"1": one, "2": two, "3": three, "4": four}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
