# Step 3: "everything from the crime shelf". A star stands for exactly one word.
from step2 import BoxShop, show

def words(subject, stars=False):
    parts = subject.split(".")
    for word in parts:
        if not word or (word != "*" or not stars) and ("*" in word or word != word.strip()):
            raise ValueError(f"not a {'pattern' if stars else 'subject'}: {subject!r}")
    return parts

def fits(pattern, subject):
    p, s = words(pattern, stars=True), words(subject)
    return len(p) == len(s) and all(a in ("*", b) for a, b in zip(p, s))

class PatternShop(BoxShop):
    def subscribe(self, name, pattern):
        words(pattern, stars=True)
        super().subscribe(name, pattern)

    def who(self, subject):                              # looks at every line of the list
        words(subject)
        names = {}                                       # a dict keeps the order, and each name once
        for pattern, people in self.wants.items():
            if fits(pattern, subject):
                names.update(dict.fromkeys(people))
        return list(names)

if __name__ == "__main__":
    shop = PatternShop()
    shop.subscribe("Kwame", "crime.night-train")
    shop.subscribe("Kwame", "sea.captain-moss")
    shop.subscribe("June", "crime.night-train")
    shop.subscribe("Halloran", "crime.*")
    shop.subscribe("Halloran", "crime.night-train")      # asked for twice, still gets one copy
    for subject, issue in (("crime.inspector-fig", 5), ("crime.night-train", 17), ("crime.new-series", 1)):
        shop.publish(subject, issue)
        print(f"{subject:20} -> {', '.join(shop.who(subject))}")
    print("Halloran's box:", show(shop.collect("Halloran")))
    try:
        shop.publish("crime.*", 1)
    except ValueError as error:
        print("refused:", error)
