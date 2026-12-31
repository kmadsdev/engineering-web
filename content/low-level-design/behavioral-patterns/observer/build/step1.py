# Step 1: a subject and its listeners. The plain loop.
# Run: python3 step1.py     or: python3 step1.py morning
import sys

class Ice:
    def __init__(self):
        self.news, self.sheet = None, []

    def subscribe(self, call):
        self.sheet.append(call)

    def leave(self, call):
        self.sheet.remove(call)

    def set(self, news):
        self.news = news
        for call in self.sheet:             # the whole pattern is this loop
            call(news)

class People:
    """The six of the scene. A call costs minutes, and somebody writes down who heard what, and when."""
    def __init__(self, ice):
        self.ice, self.minute, self.heard = ice, 0, []

    def person(self, name, minutes, and_then=None):
        def call(news):
            self.heard.append((self.minute, name, news))
            self.minute += minutes
            if and_then:
                and_then(news)
        call.__name__ = name                # so that a report can say who it was
        return call

    def table(self):
        for minute, name, news in self.heard:
            print(f"  7:{minute:02}  {name:9} hears: {news}")

def on_the_sheet(ice, spain=None):
    """Six people subscribe. Nadja leaves while she's being called, and enters her brother."""
    p = People(ice)
    def cross_out(news):
        ice.leave(nadja)
        ice.subscribe(p.person("brother", 1))
    nadja = p.person("Nadja", 1, cross_out)
    for call in (p.person("Carlotta", 1), p.person("Agda", 11), p.person("Spain", 2, spain), nadja,
                 p.person("Imre", 1), p.person("Tordis", 1)):
        ice.subscribe(call)
    return p

if __name__ == "__main__":
    ice = Ice()
    if sys.argv[1:] == ["morning"]:
        people = on_the_sheet(ice)
        ice.set("carries")
        people.table()
        names = {name for _, name, _ in people.heard}
        print("never called:", ", ".join(c.__name__ for c in ice.sheet if c.__name__ not in names) or "nobody")
    elif not sys.argv[1:]:
        ice.subscribe(lambda news: print("the sign at the shore shows:", news))
        ice.subscribe(lambda news: print("the diary notes:", news))
        ice.set("carries")
        ice.set("closed")
    else:
        sys.exit("Run: python3 step1.py     or: python3 step1.py morning")
