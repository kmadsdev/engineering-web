# Step 1: a rumor with names in it. Nobody has a map, everybody repeats the shortest way they heard.
# Run: python3 step1.py
from collections import deque

ROADS = {"Arden": ["Brook", "Fenn"], "Brook": ["Arden", "Corrie"], "Corrie": ["Brook", "Dunmore", "Elder"],
         "Dunmore": ["Corrie", "Elder", "Fenn"], "Elder": ["Corrie", "Dunmore", "Fenn"],
         "Fenn": ["Arden", "Dunmore", "Elder"]}
way = {"Arden": ["Arden"]}                  # who -> the names on their way to Salt Bay
news, circles = deque(["Arden"]), 0
while news:
    teller = news.popleft()
    for village in ROADS[teller]:
        if village in way[teller]:          # my own name is in it: I would walk in a circle
            circles += 1
        elif village not in way or len(way[teller]) + 1 < len(way[village]):
            way[village] = [village] + way[teller]
            news.append(village)            # it's news, so they will tell it too

for village in sorted(way):
    print(f"{village:8} {', '.join(way[village])}")
print(f"{circles} times somebody heard their own name and ignored the way")
