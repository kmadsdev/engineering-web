# Step 2: a round that survives its listeners. Copy, mark, try, and a handle for leaving.
# Run: python3 step2.py
import sys
from step1 import on_the_sheet

class Entry:
    __slots__ = ("call", "left")            # one line of the sheet: whom to call, and "has left"
    def __init__(self, call):
        self.call, self.left = call, False

class SafeIce:
    def __init__(self, report=None):
        self.news, self.sheet = None, []
        self.report = report or (lambda name, error: print(f"  {name} failed: {error}", file=sys.stderr))

    def subscribe(self, call):
        entry = Entry(call)
        self.sheet.append(entry)
        def leave():                        # the handle. Calling it twice does no harm
            if not entry.left:
                entry.left = True
                self.sheet.remove(entry)
                entry.call = None           # a forgotten handle keeps nobody alive
        return leave

    def leave(self, call):                  # the old way still works: look for the call
        for entry in self.sheet:
            if entry.call == call:
                entry.left, entry.call = True, None
                self.sheet.remove(entry)
                return

    def set(self, news):
        self.news = news
        self.round(news)

    def round(self, news, stop=lambda: False):
        for entry in list(self.sheet):      # a copy: the original may change now
            if stop():
                return
            if entry.left:                  # it left after the copy was made
                continue
            name = getattr(entry.call, "__name__", "somebody")
            try:
                entry.call(news)
            except Exception as error:      # one bad call costs only itself
                self.report(name, error)

if __name__ == "__main__":
    def shout(news):
        raise RuntimeError("never call this number again!")
    ice = SafeIce(report=lambda name, error: print(f"  report: {name} failed: {error}"))
    people = on_the_sheet(ice, spain=shout)
    ice.set("carries")
    people.table()
    print("on the sheet now:", ", ".join(e.call.__name__ for e in ice.sheet))
