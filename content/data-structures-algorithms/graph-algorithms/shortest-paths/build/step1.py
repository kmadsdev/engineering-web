"""Step 1: ask every road the same question, again and again, until no number changes."""
import sys

INF = float("inf")
ROADS = [("Station", "Mill", 4), ("Station", "Church", 9), ("Mill", "Church", 3),
         ("Station", "Quarry", 5), ("Quarry", "Farm", 4), ("Church", "Market", 5),
         ("Mill", "Market", 10), ("Market", "Hospital", 6),
         ("Church", "Bridge", 8), ("Bridge", "Hospital", 2)]


def ask_all(roads, start):
    minutes = {place: INF for a, b, _ in roads for place in (a, b)}
    minutes[start], rounds, changed = 0, 0, True
    while changed:
        rounds, changed = rounds + 1, False
        for a, b, cost in roads:
            for u, v in ((a, b), (b, a)):              # every road goes both ways
                if minutes[u] + cost < minutes[v]:     # faster through here?
                    minutes[v], changed = minutes[u] + cost, True
    return minutes, rounds


if __name__ == "__main__":
    roads = ROADS[::-1] if sys.argv[1:] == ["backwards"] else ROADS
    minutes, rounds = ask_all(roads, "Station")
    print(minutes)
    print(f"{rounds} rounds, {rounds * 2 * len(roads)} questions")
