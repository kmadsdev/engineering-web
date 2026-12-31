# Which doors of a dictionary lead past a replaced __setitem__?
#   python3 doors.py                        with this Python
#   python3 doors.py python3.9 python3.15   the child of dict, with each Python that's named
import subprocess, sys
from collections import UserDict

def make(Parent):
    class Lower(Parent):
        def __setitem__(self, key, value): super().__setitem__(key.lower(), value)
    return Lower

def by_key(L): d = L(); d["A"] = 1; return d
def by_update(L): d = L(); d.update({"A": 1}); return d
def by_default(L): d = L(); d.setdefault("A", 1); return d
def by_start(L): return L({"A": 1})
def by_join(L): d = L(); d |= {"A": 1}; return d
def by_keys(L): return L.fromkeys(["A"], 1)
DOORS = {"d[key] = value": by_key, "d.update(...)": by_update, "d.setdefault(...)": by_default,
         "Lower({...})": by_start, "d |= {...}": by_join, "Lower.fromkeys(...)": by_keys}

def answers(Parent):
    return ["a" if list(door(make(Parent))) == ["a"] else "A" for door in DOORS.values()]

if __name__ == "__main__":
    if sys.argv[1:] == ["row"]:
        print(sys.version.split()[0], *answers(dict))
    elif len(sys.argv) > 1:
        for python in sys.argv[1:]:
            print("Python", subprocess.run([python, __file__, "row"], capture_output=True, text=True, check=True).stdout.strip())
    else:
        print("key A goes in by        child of dict  child of UserDict")
        for name, a, b in zip(DOORS, answers(dict), answers(UserDict)):
            print(f"{name:21} {a:>9} {b:>15}")
