"""One walk in a good order answers many questions. Run: python3 onepass.py"""
from step1 import ARROWS, MINUTES, before
from step3 import order

def ways(steps, arrows, start, end):
    """On how many different paths do you get from start to end?"""
    needs, count = before(steps, arrows), {}
    for step in order(steps, arrows):
        count[step] = 1 if step == start else sum(count[n] for n in needs[step])
    return count[end]

def diamonds(n):
    """n diamonds in a row: from each corner two ways lead to the next."""
    arrows = []
    for i in range(n):
        arrows += [(f"c{i}", f"up{i}"), (f"c{i}", f"down{i}"), (f"up{i}", f"c{i+1}"), (f"down{i}", f"c{i+1}")]
    return list(dict.fromkeys(s for a in arrows for s in a)), arrows

if __name__ == "__main__":
    print("ways from milk to serve:", ways(MINUTES, ARROWS, "milk", "serve"))
    for n in (1, 10, 40):
        steps, arrows = diamonds(n)
        print(f"{n:2} diamonds: {len(steps):3} steps, {len(arrows):3} arrows, {ways(steps, arrows, 'c0', f'c{n}'):,} ways")
