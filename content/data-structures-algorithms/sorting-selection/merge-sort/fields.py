"""Sorting by two fields with two stable sorts. Run: python3 fields.py"""
photos = [("cake", "Luz", 5), ("beach", "Ferdinand", 7), ("church", "Luz", 5), ("ship", "Ferdinand", 5), ("dance", "Luz", 7)]

def show(title, rows):
    print(f"{title:28}", "  ".join(f"{day} {who[0]} {name}" for name, who, day in rows))

by_name = sorted(photos, key=lambda p: p[0])
by_day = sorted(by_name, key=lambda p: p[2])
show("click on name", by_name)
show("then a click on day", by_day)
assert by_day == sorted(photos, key=lambda p: (p[2], p[0]))
show("newest day first", sorted(by_name, key=lambda p: p[2], reverse=True))
show("turned around by [::-1]", by_day[::-1])
