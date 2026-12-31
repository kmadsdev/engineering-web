"""What a wrapped function or object loses. Run: meta.py names | time | object | method | bound"""
import functools
import gc
import inspect
import sys
import weakref


def bare(inner):
    def layer(*args, **options):
        return inner(*args, **options)
    return layer


def neat(inner):
    @functools.wraps(inner)
    def layer(*args, **options):
        return inner(*args, **options)
    return layer


def today(ticket: str, path: str = "/today") -> str:
    """The page of one family."""
    return f"page of {path}"


def names():
    for title, f in (("today itself", today), ("in a bare layer", bare(today)), ("with wraps", neat(today))):
        print(title)
        print("  __name__      ", f.__name__)
        print("  __doc__       ", f.__doc__)
        print("  signature     ", inspect.signature(f))
        print("  the code's own", f.__code__.co_name, f.__code__.co_varnames)
        print("  is today      ", f is today, "| __wrapped__ is today", getattr(f, "__wrapped__", None) is today)


def time():
    def say(word):
        print("  making the layer", word)
        def wrap(inner):
            print("  putting on", word)
            def layer():
                print("  in through", word)
                inner()
                print("  out through", word)
            return layer
        return wrap
    print("when Python carries out the def")
    @say("a")
    @say("b")
    def child():
        print("  child")
    print("at the call")
    child()


class Page:
    def __init__(self, text):
        self.text = text
    def read(self):
        return self.text
    def close(self):
        return "closed"
    def __len__(self):
        return len(self.text)
    def __eq__(self, other):
        return isinstance(other, Page) and other.text == self.text


class Knotted:                                 # knows read, and nothing else
    def __init__(self, inner):
        self.inner = inner
    def read(self):
        return self.inner.read()


class Open(Knotted):                           # hands on every name that it doesn't know
    def __getattr__(self, name):
        return getattr(self.inner, name)


def attempt(action):
    try:
        return action()
    except Exception as error:
        return f"{type(error).__name__}"


def object_():
    page = Page("Fatou slept well")
    for title, it in (("the page", page), ("Knotted", Knotted(page)), ("Open", Open(page))):
        print(f"{title:9}", "read", attempt(it.read) == page.text, "| close", attempt(lambda: it.close()),
              "| len", attempt(lambda: len(it)), "| isinstance", isinstance(it, Page),
              "| is", it is page, "| ==", it == page)


def method():
    calls = []
    def remember(inner):
        kept = {}
        @functools.wraps(inner)
        def layer(*args):
            if args not in kept:
                kept[args] = inner(*args)
            return kept[args]
        return layer

    class Album:
        def __init__(self, family):
            self.family = family
        @remember
        def cover(self):
            calls.append(self.family)
            return f"cover of {self.family}"

    class Lean(Album):
        def __init__(self, family):
            self.family = family
            self.cover = remember(functools.partial(Album.cover.__wrapped__, weakref.proxy(self)))

    for kind in (Album, Lean):
        albums = [kind(str(number)) for number in range(1000)]
        for album in albums:
            album.cover()
            album.cover()
        watch = [weakref.ref(album) for album in albums]
        del album, albums
        gc.collect()
        print(f"{kind.__name__:5} 1,000 albums, 2,000 questions, {len(calls):,} answers worked out,",
              f"{sum(ref() is not None for ref in watch):,} albums still in memory")
        calls.clear()


def bound():
    class Counted:                             # a decorator written as a class
        def __init__(self, inner):
            self.inner = inner
        def __call__(self, *args):
            return self.inner(*args)

    class Album:
        @bare
        def cover(self):
            return "cover"
        @Counted
        def back(self):
            return "back"
    album = Album()
    print("layer is a function:", attempt(album.cover), "| layer is an object:", attempt(album.back))


if __name__ == "__main__":
    parts = {"names": names, "time": time, "object": object_, "method": method, "bound": bound}
    if len(sys.argv) != 2 or sys.argv[1] not in parts:
        sys.exit("Run: meta.py " + " | ".join(parts))
    parts[sys.argv[1]]()
