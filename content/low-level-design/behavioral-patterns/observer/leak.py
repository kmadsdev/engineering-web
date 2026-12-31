# 500 windows are opened and closed. Who is still in memory, and what keeps them there?
# Run: python3 leak.py     or: python3 leak.py path     python3 leak.py circle
import ctypes, gc, os, sys, tracemalloc, weakref
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import Ice
from step2 import SafeIce

class Window:
    """Shows the news. Its picture takes 100,000 bytes."""
    drawn = 0
    def __init__(self):
        self.picture = bytearray(100_000)
    def show(self, news):
        Window.drawn += 1

class WeakIce(SafeIce):
    """Holds its listeners weakly. ref is weakref.ref or weakref.WeakMethod."""
    def __init__(self, ref):
        super().__init__(); self.ref = ref
    def subscribe(self, call):
        weak = self.ref(call)
        def forward(news):
            strong = weak()
            if strong is None: leave()       # the window is gone: cross it out
            else: strong(news)
        leave = super().subscribe(forward)
        return leave

def evening(ice, close):
    """One window stays open. 500 others are opened and closed. Then the news changes twice."""
    tracemalloc.start()
    kept = Window(); ice.subscribe(kept.show)
    gone = []
    for _ in range(500):
        w = Window()
        handle = ice.subscribe(w.show)
        if close: handle()
        gone.append(weakref.ref(w))
        del w, handle
    gc.collect()
    alive, memory = sum(r() is not None for r in gone), tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    drawn = []
    for news in ("carries", "closed"):
        Window.drawn = 0; ice.set(news); drawn.append(Window.drawn)
    return alive, memory, drawn[1], len(ice.sheet)

if __name__ == "__main__":
    if sys.argv[1:] == ["path"]:
        ice, w = Ice(), Window()
        ice.subscribe(w.show)
        read = lambda address: ctypes.c_uint64.from_address(address).value
        sheet = ice.sheet
        table = read(id(sheet) + 24)                 # PyListObject.ob_item
        method = read(table)                         # the first entry
        assert method == id(sheet[0]) and read(method + 24) == id(w)      # PyMethodObject.im_self
        assert read(method + 16) == id(Window.show)                       # PyMethodObject.im_func
        print(f"the sheet, a list      {sys.getsizeof([]):7,} bytes   + 24: address of its table")
        print(f"the table              {sys.getsizeof(sheet) - sys.getsizeof([]):7,} bytes   +  0: address of entry 0, a bound method")
        print(f"the bound method       {sys.getsizeof(sheet[0]):7,} bytes   + 16: the function Window.show    + 24: the window")
        print(f"the window's picture   {len(w.picture):7,} bytes")
    elif sys.argv[1:] == ["circle"]:
        gc.disable()                                 # so that the collector comes when we call it, and not by chance
        ice, w = WeakIce(weakref.WeakMethod), Window()
        w.button = w                                 # the window knows its button, and the button its window
        ice.subscribe(w.show)
        del w                                        # closed
        for when in ("closed, before the garbage collector", "after it"):
            Window.drawn = 0; ice.set(when)
            print(f"{when:40} drawn {Window.drawn} time{'s' if Window.drawn != 1 else ''}")
            gc.collect()
    elif not sys.argv[1:]:
        print(f"{'':34}{'windows alive':>14}{'memory':>12}{'drawn per news':>16}{'lines':>7}")
        for name, ice, close in (("nobody leaves", SafeIce(), False), ("each window leaves", SafeIce(), True),
                                 ("weakref.WeakMethod, nobody leaves", WeakIce(weakref.WeakMethod), False),
                                 ("weakref.ref, nobody leaves", WeakIce(weakref.ref), False)):
            alive, memory, drawn, lines = evening(ice, close)
            print(f"{name:34}{alive:14}{memory / 1e6:9.1f} MB{drawn:16}{lines:7}")
    else:
        sys.exit("Run: python3 leak.py     or: python3 leak.py path     python3 leak.py circle")
