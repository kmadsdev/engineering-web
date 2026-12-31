# The slow motion: a walk by position, one name per second, while Ada leaves and Abel joins.
# Run: python3 slow.py
names = ["Ada", "Liv", "Mirja", "Valentin", "Wanda", "Zeno"]
written, place = [], 0


def show(time, what):
    row = " ".join(f"[{n}]" if i == place else n for i, n in enumerate(names))
    print(f"{time:3.1f} s  {what:15} place {place}   {row}")


show(0, "start")
for second in range(1, 7):
    if place < len(names):
        written.append(names[place])
        place += 1
        show(second, "takes " + written[-1])
    if second == 2:
        names.remove("Ada")
        show(2.5, "Ada leaves")
    if second == 3:
        names.insert(0, "Abel")
        show(3.5, "Abel joins")
print("taken:", *written)
assert written == ["Ada", "Liv", "Valentin", "Valentin", "Wanda", "Zeno"] and len(names) == len(written) == 6
