# The same question in Python, then in Java. Run: python3 who.py
import os, sys
from dataclasses import dataclass
from types import MappingProxyType
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from start import start

@dataclass(frozen=True)
class Cake:
    name: str
    tins: object

def row(way, inner, given):
    try:
        given["star"] = 26
        holder = "can add"
    except TypeError:
        holder = "refused"
    before = len(given)
    inner["heart"] = 24
    print(f"{way:38} {holder:10}", "stays as it was" if len(given) == before else "changes for everybody")

print(f"{'Python':38} {'receiver':10} after the maker writes on it")
new = lambda: {"round": 26, "square": 20}
a = new(); row("frozen dataclass with a dict", a, Cake("birthday", a).tins)
b = new(); row("MappingProxyType(tins)", b, MappingProxyType(b))
c = new(); row("MappingProxyType(dict(tins))", c, MappingProxyType(dict(c)))
if sys.version_info >= (3, 15):
    d = new(); row("frozendict(tins), new in 3.15", d, frozendict(d))
print()
done = start("Who.java")
print((done.stdout + done.stderr).rstrip())
