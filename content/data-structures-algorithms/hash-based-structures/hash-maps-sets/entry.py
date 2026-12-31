"""How often does a dict search? Every search of a new key object calls its __hash__ once. python3 entry.py"""
from collections import defaultdict
class Key(str):
    searches = 0
    def __hash__(self):
        Key.searches += 1
        return super().__hash__()

def ask_first(d, k):
    if k not in d: d[k] = []
    d[k].append(1)
def setdefault(d, k): d.setdefault(k, []).append(1)
def get_put(d, k): d[k] = d.get(k, 0) + 1
def plus(d, k): d[k] += 1

print(f"{'':<34}new key  known key")
for text, work, kind in (("if k not in d: ...; d[k].append(x)", ask_first, dict), ("d.setdefault(k, []).append(x)", setdefault, dict),
                         ("d[k] = d.get(k, 0) + 1", get_put, dict), ("defaultdict(int): d[k] += 1", plus, lambda: defaultdict(int))):
    d, counts = kind(), []
    for _ in range(2):
        Key.searches = 0
        work(d, Key("Ana"))
        counts.append(Key.searches)
    print(f"{text:<34}{counts[0]:>7}{counts[1]:>11}")
