"""Step 1: the news goes round by phone. A queue, and one mark per person."""
from collections import deque

LISTS = """Adebayo: Bela Cem Dara Emil
Bela: Adebayo Cem Fenna
Cem: Adebayo Bela Fenna
Dara: Adebayo Fenna
Emil: Adebayo Fenna Gitta
Fenna: Bela Cem Dara Emil Gitta Hugo
Gitta: Emil Fenna Sibel
Hugo: Fenna Jurek
Jurek: Hugo Sibel
Sibel: Gitta Jurek"""
graph = {}
for line in LISTS.splitlines():
    name, friends = line.split(": ")
    graph[name] = friends.split()


def search(graph, start):
    ring = {start: 0}                    # who has heard it, and in which ring
    queue = deque([start])               # who still has to call
    while queue:
        person = queue.popleft()         # the one who has waited longest
        for friend in graph[person]:
            if friend not in ring:       # the first call for this friend
                ring[friend] = ring[person] + 1
                queue.append(friend)     # marked and queued in the same moment
    return ring


if __name__ == "__main__":
    for person, number in search(graph, "Adebayo").items():
        print(number, person)
