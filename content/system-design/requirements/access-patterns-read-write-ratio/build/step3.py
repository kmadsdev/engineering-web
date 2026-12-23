"""Step 3: a notebook, sorted by name, that says on which page of the wall a drawer is."""
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import MAKERS, by_maker, pages

class WallWithNotebook(Wall):
    def __init__(self, rows, order):
        super().__init__(rows, order)
        entries = [(row[NAME], str(n)) for n in range(len(self.ends)) for row in self.page(n)]
        self.notebook = Wall(entries, NAME, per_page=60)            # an entry is short: 60 fit on a page
        self.opened = 0

def by_notebook(wall, name):
    before = wall.notebook.opened
    entry = wall.notebook.find(name)                                # first the notebook ...
    wall.opened += wall.notebook.opened - before
    if not entry: return []
    return [row for row in wall.page(int(entry[0][1])) if row[NAME] == name]    # ... then one page of the wall

if __name__ == "__main__":
    wall = WallWithNotebook(DRAWERS, MAKER)
    print("aspirin:", by_notebook(wall, "aspirin"), "| pages opened:", wall.opened)
    print(f"one medicine {pages(wall, by_notebook, NAMES):.1f}, all of one maker {pages(wall, by_maker, MAKERS):.1f},",
          f"notebook {len(wall.notebook.ends)} pages")
