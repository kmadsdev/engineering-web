# Exercise 3: Tilda remembers the latest date that she has seen, and refuses a book that is older.
WEEK = {"Alma": 0, "Berit": 1, "Corinna": 6, "Dagny": 16}          # when the lemon reached each book
LEMON, OLD = "2026-04-05", "1950-01-01"

def read(name, week):
    return LEMON if week >= WEEK[name] else OLD

def eat(visits, remember):
    seen, plates = "", []
    for week, choices in visits:
        for name in choices:                                       # the first table that is new enough
            date = read(name, week)
            if not remember or date >= seen:
                seen = max(seen, date)
                plates.append(f"{name}: {'lemon' if date == LEMON else 'no lemon'}")
                break
        else:
            plates.append("nobody is new enough: wait")
    return " | ".join(plates)

print("forgets:         ", eat([(4, ["Berit"]), (5, ["Dagny", "Berit"])], False))
print("remembers:       ", eat([(4, ["Berit"]), (5, ["Dagny", "Berit"])], True))
print("only Dagny there:", eat([(4, ["Berit"]), (5, ["Dagny"])], True))
