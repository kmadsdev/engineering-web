# Exercise 3: a dictionary that writes every key in small letters, whichever door is used.
from collections.abc import MutableMapping

class Lower(MutableMapping):
    def __init__(self, *args, **kw): self._data = {}; self.update(*args, **kw)
    def __setitem__(self, key, value): self._data[key.lower()] = value
    def __getitem__(self, key): return self._data[key.lower()]
    def __delitem__(self, key): del self._data[key.lower()]
    def __iter__(self): return iter(self._data)
    def __len__(self): return len(self._data)

names = Lower(DUCK=1)
names["Drone"] = 2
names.update({"BIRD": 3})
names.setdefault("Boat", 4)
print(sorted(names), "| asked for dUcK:", names["dUcK"])
try:
    names |= {"CROW": 5}
except TypeError as error:
    print("|= is refused:", type(error).__name__)
assert all(key == key.lower() for key in names) and len(names) == 4
