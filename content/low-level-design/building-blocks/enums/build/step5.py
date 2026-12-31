# Step 5: the logbook. The same numbers, read with three posters.
from collections import Counter
OLD = {1: "green", 2: "yellow", 3: "red"}
PAINTED = {1: "green", 2: "yellow", 3: "purple", 4: "red"}      # the painter's new poster: purple in the middle
APPENDED = {1: "green", 2: "yellow", 3: "red", 4: "purple"}     # the same flag at the end

def days(poster, flown):                        # what the lifeguard writes down
    number = {color: n for n, color in poster.items()}
    return [number[color] for color, count in flown.items() for _ in range(count)]

def season(poster, book):                       # what somebody reads later
    return ", ".join(f"{poster.get(n, f'{n} = ?')} {count}" for n, count in sorted(Counter(book).items()))

LAST = {"green": 52, "yellow": 28, "red": 12}
THIS = {"green": 47, "yellow": 27, "purple": 8, "red": 10}

if __name__ == "__main__":
    assert sum(LAST.values()) == sum(THIS.values()) == 30 + 31 + 31
    last, painted, appended = days(OLD, LAST), days(PAINTED, THIS), days(APPENDED, THIS)
    print("last summer, old poster      ", season(OLD, last))
    print("last summer, painted poster  ", season(PAINTED, last))
    print("this summer, painted poster  ", season(PAINTED, painted))
    print("this summer, old poster      ", season(OLD, painted))
    print("last summer, purple at end   ", season(APPENDED, last))
    print("painted book, purple at end  ", season(APPENDED, painted))
    print("written with purple at end   ", season(APPENDED, appended))
