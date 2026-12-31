# One morning, four loops: who has heard "carries" at the end? Spain's new owner shouts, Nadja leaves.
# Run: python3 morning.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Ice, on_the_sheet
from step2 import SafeIce

class CopyOnly(Ice):
    def set(self, news):
        self.news = news
        for call in list(self.sheet):
            call(news)

def shout(news):
    raise RuntimeError("never call this number again!")

NAMES = ["Carlotta", "Agda", "Spain", "Nadja", "Imre", "Tordis", "brother"]
rows = {}
for title, ice, spain in (("plain, nobody shouts", Ice(), None), ("plain", Ice(), shout),
                          ("copy", CopyOnly(), shout), ("copy, mark, try", SafeIce(lambda *_: None), shout)):
    people = on_the_sheet(ice, spain)
    try:
        ice.set("carries")
        end = "returns"
    except RuntimeError:
        end = "raises"
    rows[title] = ({name: f"7:{minute:02}" for minute, name, _ in people.heard}, end)
print(f"{'':22}" + "".join(f"{n:>9}" for n in NAMES) + "   set()")
for title, (heard, end) in rows.items():
    print(f"{title:22}" + "".join(f"{heard.get(n, '-'):>9}" for n in NAMES) + f"   {end}")
assert "Imre" not in rows["plain, nobody shouts"][0] and rows["copy, mark, try"][0]["Imre"] == "7:15"
