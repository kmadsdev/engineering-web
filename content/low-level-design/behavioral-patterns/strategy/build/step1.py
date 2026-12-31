# Step 1: Veit sorts. He knows which two to compare next, and nothing about pumpkins.
from collections import namedtuple

Thing = namedtuple("Thing", "name kg color shape stem")
WALL, LANTERN = Thing("wall", 0, 0, 0, 0), Thing("lantern", 0, 0, 0, 0)
ENTRIES = [Thing("A", 14, 5, 4, 3), Thing("B", 9, 2, 1, 2), Thing("C", 22, 4, 3, 5),
           Thing("D", 17, 3, 5, 4), Thing("E", 11, 1, 2, 1)]
FIRST = 2                                   # places 0 and 1 of the room aren't the table

def oksana(a, b):                           # a rule: is a better than b?
    return a.kg > b.kg

def veit(room, better):
    best = FIRST
    for i in range(FIRST + 1, len(room)):   # the best one goes to the left end
        if better(room[i], room[best]):
            best = i
    room[FIRST], room[best] = room[best], room[FIRST]
    for i in range(FIRST + 2, len(room)):   # each further one goes left while it's better
        j = i
        while room[j - 1] is not WALL and better(room[i], room[j - 1]):
            j -= 1
        room.insert(j, room.pop(i))

def show(judge):
    def asked(a, b):                        # the same rule, and it prints what it's asked
        answer = judge(a, b)
        asked.count += 1
        print(f"{asked.count:3}  {a.name} better than {b.name}?  {'yes' if answer else 'no'}")
        return answer
    asked.count = 0
    room = [WALL, LANTERN] + ENTRIES
    veit(room, asked)
    print("stool:", room[1].name, "  table:", *(t.name for t in room[FIRST:]))

if __name__ == "__main__":
    show(oksana)
