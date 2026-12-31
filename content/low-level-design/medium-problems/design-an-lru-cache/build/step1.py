# Step 1: the whole party in one list, searched from the front. Slow, and easy to believe. Run: python3 step1.py
class SlowCache:
    def __init__(self, places):
        self.places = places
        self.line = []                              # front first, each entry is (number, trick)

    def get(self, key, default=None):
        for entry in self.line:
            if entry[0] == key:
                self.line.remove(entry)
                self.line.insert(0, entry)          # whoever is called goes to the front
                return entry[1]
        return default

    def put(self, key, value):
        self.line = [entry for entry in self.line if entry[0] != key]
        self.line.insert(0, (key, value))
        del self.line[self.places:]                 # whoever has no place leaves at the end


if __name__ == "__main__":
    party = SlowCache(4)
    for number, trick in [(1, "cartwheel"), (3, "whistles"), (7, "handstand"), (5, "juggles")]:
        party.put(number, trick)
    print("in line ", [number for number, trick in party.line])
    print("call 3  ", party.get(3), [number for number, trick in party.line])
    party.put(8, "yodels")
    print("8 joins ", [number for number, trick in party.line])
    print("call 1  ", party.get(1, "not in the room"))
