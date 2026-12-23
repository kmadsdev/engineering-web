"""Step 5: a new rule. Whoever opens a drawer signs on the drawer's page. From now on, looking is writing."""
from step1 import DRAWERS, MAKER, NAME
from step3 import WallWithNotebook, by_notebook
from step4 import customers, favorites

class SignedWall(WallWithNotebook):
    written = 0

    def sign(self, name):                                   # the signature is a new version of the whole page
        self.write_page(self.where(name))

    def where(self, name):
        return int(self.notebook.find(name)[0][1])

    def write_page(self, n):
        self.written += 1
        self.file.seek(n * 1000); data = self.file.read(1000)
        self.file.seek(n * 1000); self.file.write(data)

def day(rule, tray):
    wall, pad = SignedWall(DRAWERS, MAKER), []
    asked = [name for name in customers(120) if name not in tray]
    for name in asked:
        by_notebook(wall, name)
        if rule == "at once": wall.sign(name)
        if rule == "in the evening": pad.append(name)       # a line on a pad: no page yet, and lost if the pad is lost
    for n in {wall.where(name) for name in pad}: wall.write_page(n)
    return len(asked), wall.opened, wall.written

if __name__ == "__main__":
    print("signature        drawers opened   pages read   pages written")
    for rule in ("none", "at once", "in the evening"):
        print("{:17}{:14}{:13}{:16}".format(rule, *day(rule, favorites(30))))
