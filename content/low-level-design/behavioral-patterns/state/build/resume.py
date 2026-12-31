# resume.py: a function that is called again whenever bytes arrive. Where does it keep what it has decided?
import sys

LONGEST = 255                             # SOCKS5 has one byte for the length of a name

class ByHand:
    """The decision lies in a local variable, as in the case on the page."""
    def __init__(self, name):
        self.state, self.name = "INIT", name

    def step(self, data):
        resolve_here = False              # set again at every call
        if self.state == "INIT":
            if len(self.name) > LONGEST:
                resolve_here = True       # decided: the name is too long for the proxy
            self.state = "GREETING"
        if self.state == "GREETING":
            if not data:
                return None               # nothing there yet, call me again
            self.state = "REQUEST"
        return "address (4 bytes)" if resolve_here else f"name ({len(self.name)} bytes)"

class Kept(ByHand):
    """The decision is part of the state."""
    def step(self, data):
        if self.state == "INIT":
            self.resolve_here = len(self.name) > LONGEST
            self.state = "GREETING"
        if not data:
            return None
        self.state = "REQUEST"
        return "address (4 bytes)" if self.resolve_here else f"name ({len(self.name)} bytes)"

async def as_coroutine(name):
    resolve_here = len(name) > LONGEST    # an ordinary local variable, and the compiler keeps it
    await Bytes()
    return "address (4 bytes)" if resolve_here else f"name ({len(name)} bytes)"

class Bytes:
    def __await__(self):
        data = b""
        while not data:
            data = yield
        return data

class Coroutine:
    def __init__(self, name):
        self.run = as_coroutine(name)
        self.run.send(None)               # runs up to the first await

    def step(self, data):
        try:
            self.run.send(data)
        except StopIteration as end:
            return end.value

if __name__ == "__main__":
    for title, calls in (("fast proxy: its answer is there at the first call", [b"\5\0"]),
                         ("slow proxy: the first call finds nothing", [b"", b"\5\0"])):
        print(title)
        for kind in (ByHand, Kept, Coroutine):
            machine = kind("a" * 300)
            for data in calls:
                sent = machine.step(data)
            print(f"  {kind.__name__:10} sends the {sent}")
